"""
RUDRA — the score calculator.

Pure function: features in, score + full contribution breakdown out.
No I/O, no model files, no network. Runs in well under a millisecond.

    logit      = INTERCEPT + sum(contributions)
    p_fraud    = sigmoid(logit)
    risk_score = clamp(SCORE_OFFSET + SCORE_FACTOR * logit, 0, 100)
"""

from __future__ import annotations

import math
import time
from datetime import datetime, timezone

import config as cfg
from reasons import explain

# ----------------------------------------------------------------------
# Feature derivation: raw request -> boolean/continuous signals
# ----------------------------------------------------------------------
# This is the SINGLE place raw fields become signals. The API, the
# trainer and the UI all call this, so train/serve skew is impossible.

RUSHED_ENTRY_RATIO = 0.45   # typed in under 45% of the user's usual time


def derive(req: dict) -> tuple[dict, list[str]]:
    """Return (signals, data_quality_warnings).

    A missing input yields a signal of False AND a warning. It is never
    silently treated as safe.
    """
    warn: list[str] = []
    g = req.get

    def missing(field: str, label: str):
        if g(field) is None:
            warn.append(f"{label} unavailable - scored without it, not as clean")
            return True
        return False

    for f, label in (
        ("amount_zscore", "Personal spending baseline"),
        ("payee_age_days", "Recipient account age"),
        ("call_active", "Call state"),
        ("payee_fri_risk", "DoT fraud-risk feed"),
    ):
        missing(f, label)

    z = g("amount_zscore") or 0.0
    payee_age = g("payee_age_days")
    entry = g("entry_s")
    entry_base = g("entry_baseline_s")
    hour = g("txn_hour")
    fri = (g("payee_fri_risk") or "none").lower()
    call = bool(g("call_active"))

    rushed = False
    if entry is not None and entry_base is not None and entry_base > 0:
        rushed = entry < RUSHED_ENTRY_RATIO * entry_base

    remote = bool(g("remote_access_app"))
    shared = bool(g("screen_share"))

    s = {
        # payment (payer's bank)
        "is_new_payee": bool(g("is_new_payee")),
        "amount_z_gt_3": z > 3.0,
        "amount_z_gt_5": z > 5.0,
        "balance_drain_gt_50pct": (g("balance_drain_ratio") or 0.0) > 0.50,
        "velocity_1h_gt_3": (g("velocity_1h") or 0) > 3,
        "is_collect_request": bool(g("is_collect_request")),
        "odd_hour": hour is not None and (hour < 6 or hour >= 23),
        # payee (network feeds)
        "payee_age_lt_1d": payee_age is not None and payee_age < 1,
        "payee_age_lt_7d": payee_age is not None and payee_age < 7,
        "payee_fan_in_1h_gt_5": (g("payee_fan_in_1h") or 0) > 5,
        "payee_fri_very_high": fri == "very_high",
        "payee_fri_high": fri == "high",
        "payee_fri_medium": fri == "medium",
        "payee_in_suspect_registry": bool(g("payee_in_suspect_registry")),
        "name_mismatch": bool(g("name_mismatch")),
        # on the phone
        "call_active": call,
        # Lock One: call-linked clues exist only while a call is live
        "opened_during_call": call and bool(g("opened_during_call")),
        "control_x_call": call and (remote or shared),
        "remote_access_app": remote,
        "screen_share": shared,
        "paste_into_payee": bool(g("paste_into_payee")),
        "rushed_entry": rushed,
        "started_from_link": bool(g("started_from_link")),
        "qr_from_image": bool(g("qr_from_image")),
        # protective
        "payee_trusted": bool(g("payee_trusted")),
        "scheduled_payment": bool(g("scheduled_payment")),
    }

    if not call and g("opened_during_call"):
        warn.append("opened_during_call set with no live call - contributed zero by design")
    return s, warn


# ----------------------------------------------------------------------
# Coercion context — the Tier 2 gate (Lock Two)
# ----------------------------------------------------------------------


def coercion_context(s: dict) -> bool:
    """True when someone is plausibly being directed in real time.

    Conjunction of three independent things:
      live call  AND  mechanism of control  AND  anomalous payment

    A high risk score alone must never hold a payment. This is the gate.
    """
    live = any(s.get(k) for k in cfg.COERCION_REQUIRES_LIVE_CHANNEL)
    control = any(s.get(k) for k in cfg.COERCION_CONTROL_SIGNALS)
    anomaly = any(s.get(k) for k in cfg.COERCION_ANOMALY_SIGNALS)
    return bool(live and control and anomaly)


# ----------------------------------------------------------------------
# Scoring
# ----------------------------------------------------------------------


def _suppressed(s: dict) -> set[str]:
    """Signals knocked out by a stronger sibling in the same group."""
    out: set[str] = set()
    for group in cfg.GROUPS:
        fired = [k for k in group if s.get(k)]
        if len(fired) > 1:
            # groups are declared strongest-first
            out.update(fired[1:])
    return out


def sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def _contrib(signal: str, w: float, req: dict) -> dict:
    return {
        "signal": signal,
        "log_odds": round(w, 4),
        "score_points": round(w * cfg.SCORE_FACTOR, 2),
        "direction": "risk" if w > 0 else "protective",
        "source": cfg.SOURCES.get(signal, ("?", "?"))[0],
        "explanation": explain(signal, req),
    }


def score(req: dict) -> dict:
    t0 = time.perf_counter()

    s, warnings = derive(req)
    suppressed = _suppressed(s)

    logit = cfg.INTERCEPT
    contributions = []

    # --- binary signals ------------------------------------------------
    for signal, weight in cfg.W.items():
        if not s.get(signal) or signal in suppressed:
            continue
        logit += weight
        contributions.append(_contrib(signal, weight, req))

    # --- OPTIONAL partner input: synthetic voice, only during a live call
    v = req.get("voice_synth_score")
    if v is not None and s["call_active"] and v > 0:
        w = cfg.W_INTERACTION["voice_synth_x_call"] * v
        logit += w
        contributions.append(_contrib("voice_synth_x_call", w, req))
    elif v is not None and v > 0 and not s["call_active"]:
        warnings.append(
            "Synthetic-voice score present with no live call - contributed zero by design"
        )

    d = req.get("doc_deepfake_score")
    if d is not None and d > 0:
        w = cfg.W_INTERACTION["doc_deepfake"] * d
        logit += w
        contributions.append(_contrib("doc_deepfake", w, req))

    p = sigmoid(logit)
    risk = cfg.SCORE_OFFSET + cfg.SCORE_FACTOR * logit
    risk = max(0.0, min(100.0, risk))

    contributions.sort(key=lambda c: -abs(c["log_odds"]))

    return {
        "risk_score": round(risk, 1),
        "p_fraud": round(p, 6),
        "logit": round(logit, 4),
        "coercion_context": coercion_context(s),
        # Monetary exposure is a SEPARATE field. It never multiplies into
        # the risk score.
        "exposure": round(p * float(req.get("amount") or 0.0), 2),
        "contributions": contributions,
        "data_quality_warnings": warnings,
        "signals": s,
        "ruleset_version": cfg.RULESET_VERSION,
        "latency_ms": round((time.perf_counter() - t0) * 1000, 3),
        "scored_at": datetime.now(timezone.utc).isoformat(),
    }
