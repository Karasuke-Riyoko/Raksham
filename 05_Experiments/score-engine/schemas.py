"""
RUDRA — request/response contracts.

Freeze this file first. Every other member builds against it.
Pydantic v2. Falls back to plain dataclasses if pydantic is absent so the
scorer still runs in a bare environment.
"""

from __future__ import annotations

from typing import Literal, Optional

try:
    from pydantic import BaseModel, Field

    _HAS_PYDANTIC = True
except ImportError:  # pragma: no cover
    _HAS_PYDANTIC = False
    from dataclasses import dataclass, field as _field

    def Field(default=None, **kw):  # type: ignore
        return default

    class BaseModel:  # type: ignore
        def __init__(self, **kw):
            for k, v in kw.items():
                setattr(self, k, v)

        def model_dump(self):
            return dict(self.__dict__)


ReportMatch = Literal["none", "weak", "confirmed"]
FriRisk = Literal["none", "medium", "high", "very_high"]


class ScoreRequest(BaseModel):
    """One payment event, at the moment Pay is tapped - before the PIN screen.

    Every field is optional except the identity/amount core. A missing
    field is NOT the same as a negative one: see data_quality_warnings in
    the response. Unknown is unknown.
    """

    event_id: str
    timestamp: str                       # ISO-8601 UTC
    user_id: str
    amount: float
    currency: str = "INR"

    # --- payment (payer's own bank) -------------------------------------
    amount_zscore: Optional[float] = None       # vs user's own 30d history
    is_new_payee: Optional[bool] = None
    payee_trusted: Optional[bool] = None        # >90d known, repeat history
    txn_hour: Optional[int] = None              # 0-23 local
    velocity_1h: Optional[int] = None           # payer's outgoing, last hour
    balance_drain_ratio: Optional[float] = None  # 0..1 of available balance
    is_collect_request: Optional[bool] = None   # MERCHANT collect only
    scheduled_payment: Optional[bool] = None

    # --- payee (network feeds: NPCI / RBI DPIP / DoT FRI / I4C) ---------
    payee_age_days: Optional[float] = None      # age of recipient account
    payee_fan_in_1h: Optional[int] = None       # distinct senders, last hour
    payee_fri_risk: Optional[FriRisk] = None    # DoT Financial Fraud Risk Indicator
    payee_in_suspect_registry: Optional[bool] = None  # I4C Central Suspect Registry
    name_mismatch: Optional[bool] = None        # verified bank name vs label shown

    # --- on the phone (inside the bank / UPI app) ------------------------
    # Call state is YES/NO only. Never the number, never the audio.
    call_active: Optional[bool] = None
    opened_during_call: Optional[bool] = None
    remote_access_app: Optional[bool] = None
    screen_share: Optional[bool] = None
    session_duration_s: Optional[float] = None
    paste_into_payee: Optional[bool] = None
    entry_s: Optional[float] = None              # amount/payee entry time, this event
    entry_baseline_s: Optional[float] = None     # this user's usual (NOT the PIN pad)
    started_from_link: Optional[bool] = None     # UPI intent from another app
    qr_from_image: Optional[bool] = None         # QR from gallery, not camera

    # --- OPTIONAL partner inputs. Nothing depends on them. ---------------
    voice_synth_score: Optional[float] = None    # 0..1, phone maker / dialer only
    doc_deepfake_score: Optional[float] = None   # 0..1


class Contribution(BaseModel):
    """One signal's effect on the score, in log-odds and in score points."""

    signal: str
    log_odds: float
    score_points: float
    direction: Literal["risk", "protective"]
    explanation: str


class ScoreResponse(BaseModel):
    event_id: str
    risk_score: float                 # 0-100, what the policy routes on
    p_fraud: float                    # calibrated probability, 0..1
    logit: float
    tier: int                         # 0 | 1 | 2  (3 is ops-only, not here)
    action: Literal["silent_pass", "contextual_nudge", "coercion_hold"]
    coercion_context: bool
    exposure: float                   # p_fraud * amount, kept SEPARATE
    reasons: list                     # plain-language, top-N
    contributions: list               # full breakdown, for the analyst view
    data_quality_warnings: list
    ruleset_version: str
    latency_ms: float
    scored_at: str
    is_automated_block_authorized: bool = False
