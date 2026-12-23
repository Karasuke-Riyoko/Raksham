"""
RUDRA — 3-tier policy router.

The scorer says how risky. The router says what, if anything, the user
sees. These are deliberately separate: you can retune the model without
touching user-facing policy, and vice versa.

    Tier 0  silent pass        no interruption at all
    Tier 1  contextual nudge   ONE question, 10 s read, then one tap
    Tier 2  coercion hold      15-min hold; cleared early by the trusted
                               contact she chose in advance + the bank
    (Tier 3 is an ops-side discovery lane. It never reaches the user and
     is not produced here.)

Three things can downgrade a tier, and all three exist to protect the
user's attention rather than the bank's metrics:
    - trusted payee with no coercion     -> straight to Tier 0
    - every available reason already shown recently -> Tier 0
    - nudge budget exhausted for this user -> Tier 0
"""

from __future__ import annotations

import time
from collections import defaultdict

import config as cfg
from reasons import explain, nudge_question


class PolicyState:
    """In-memory per-user state. Swap for Redis in deployment.

    Tracks the last tier (for hysteresis) and which reason codes have
    been shown recently (for the nudge budget).
    """

    def __init__(self, clock=time.time):
        self._last_tier: dict[str, int] = {}
        self._shown: dict[str, dict[str, float]] = defaultdict(dict)
        self._nudges: dict[str, list[float]] = defaultdict(list)
        self._clock = clock

    def last_tier(self, user_id: str) -> int:
        return self._last_tier.get(user_id, 0)

    def recently_shown(self, user_id: str, reason: str) -> bool:
        ts = self._shown[user_id].get(reason)
        if ts is None:
            return False
        window = cfg.NUDGE_BUDGET_PER_REASON_HOURS * 3600
        return (self._clock() - ts) < window

    def budget_exhausted(self, user_id: str) -> bool:
        """True once the user has hit the daily interruption ceiling."""
        now = self._clock()
        recent = [t for t in self._nudges[user_id] if now - t < 86400]
        self._nudges[user_id] = recent
        return len(recent) >= cfg.MAX_NUDGES_PER_USER_PER_DAY

    def record(self, user_id: str, tier: int, reasons: list[str]) -> None:
        self._last_tier[user_id] = tier
        if tier >= 1:
            now = self._clock()
            for r in reasons:
                self._shown[user_id][r] = now
            if tier == 1:
                self._nudges[user_id].append(now)


def route(scored: dict, req: dict, state: PolicyState) -> dict:
    """Map a score to a tier and, if any, the single thing the user sees."""
    user_id = req.get("user_id", "anon")
    risk = scored["risk_score"]
    coercion = scored["coercion_context"]
    signals = scored["signals"]

    # --- short circuit: a payee they pay regularly, with nothing live ---
    if signals.get("payee_trusted") and not coercion:
        state.record(user_id, 0, [])
        return _result(0, [], scored, req, note="trusted payee, no coercion context")

    # --- hysteresis: if they were already at a tier, hold it slightly ---
    prev = state.last_tier(user_id)
    t1 = cfg.T1 - (cfg.HYST if prev >= 1 else 0.0)
    t2 = cfg.T2 - (cfg.HYST if prev >= 2 else 0.0)

    # --- the gate: Tier 2 needs score AND coercion, never score alone ---
    if risk >= t2 and coercion:
        tier = 2
    elif risk >= t1:
        tier = 1
    else:
        tier = 0

    # --- pick reasons: risk-increasing contributions, strongest first ---
    candidates = [c["signal"] for c in scored["contributions"] if c["direction"] == "risk"]

    if tier == 1:
        if not candidates:
            state.record(user_id, 0, [])
            return _result(0, [], scored, req, note="no risk reason to show")

        # Daily ceiling first. Attention is the scarce resource here.
        if state.budget_exhausted(user_id):
            state.record(user_id, 0, [])
            return _result(0, [], scored, req,
                           note="daily nudge budget exhausted; staying silent")

        # ONLY the strongest reason is eligible. If we have already told
        # them the most important thing about this payment, telling them
        # the second-most-important thing is just another excuse to
        # interrupt. Falling through to the next reason is how a budget
        # quietly stops being a budget.
        if state.recently_shown(user_id, candidates[0]):
            state.record(user_id, 0, [])
            return _result(0, [], scored, req,
                           note=f"top reason '{candidates[0]}' already shown within "
                                f"{cfg.NUDGE_BUDGET_PER_REASON_HOURS}h")

    chosen = candidates[:1] if tier == 1 else candidates[:3]
    state.record(user_id, tier, chosen)
    return _result(tier, chosen, scored, req)


def _result(tier: int, reasons: list[str], scored: dict, req: dict, note: str = "") -> dict:
    action = {0: "silent_pass", 1: "contextual_nudge", 2: "coercion_hold"}[tier]
    amount = req.get("amount")

    out = {
        "event_id": req.get("event_id"),
        "tier": tier,
        "action": action,
        "risk_score": scored["risk_score"],
        "p_fraud": scored["p_fraud"],
        "coercion_context": scored["coercion_context"],
        "exposure": scored["exposure"],
        "reasons": [
            {
                "code": r,
                "en": explain(r, req, "en"),
                "hi": explain(r, req, "hi"),
            }
            for r in reasons
        ],
        "data_quality_warnings": scored["data_quality_warnings"],
        "ruleset_version": scored["ruleset_version"],
        "latency_ms": scored["latency_ms"],
        "scored_at": scored["scored_at"],
        # Never true in a prototype. An unauthorized system does not get
        # to stop someone's money.
        "is_automated_block_authorized": False,
    }

    if tier == 1 and reasons:
        out["question"] = nudge_question(reasons[0], amount)
        out["question_hi"] = nudge_question(reasons[0], amount, "hi")
        out["read_seconds"] = cfg.NUDGE_READ_SECONDS
    if tier == 2:
        out["hold_minutes"] = cfg.COOLING_PERIOD_MINUTES
        # Early clear: the trusted contact the customer CHOSE IN ADVANCE
        # (opt-in at setup) confirms, plus a bank check.
        out["override"] = "trusted_contact_confirmation"
    if note:
        out["policy_note"] = note
    return out
