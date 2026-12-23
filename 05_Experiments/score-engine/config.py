"""
RUDRA — scoring configuration.

SINGLE SOURCE OF TRUTH for weights and thresholds. Nothing else in the
codebase may hardcode a number that appears here.

----------------------------------------------------------------------
HOW THE SCORE WORKS (read this before changing a number)
----------------------------------------------------------------------
Every signal contributes WEIGHT IN LOG-ODDS, not arbitrary points.

    logit     = INTERCEPT + sum(contributions)
    p_fraud   = sigmoid(logit)                  # calibrated probability
    risk_score= SCORE_OFFSET + SCORE_FACTOR*logit   # 0-100 display score

A weight of +0.69 doubles the odds. A weight of +1.39 quadruples them.
This is the same construction as a FICO-style credit scorecard, where
points are a linear rescaling of log-odds.

WHY NOT ADDITIVE POINTS CAPPED AT 100:
  Capped additive points saturate. Once three strong signals fire you sit
  at 100 and a fourth signal is invisible, so the model cannot tell
  "suspicious" from "overwhelming". Log-odds never saturate, and the
  sigmoid does the bounding for you.

THESE WEIGHTS ARE DECLARED PRIORS, NOT FITTED VALUES.
  When labelled data exists, fit sklearn LogisticRegression over the same
  feature vector and replace the numbers below. No other file changes.
  See calibrate.py. Never describe these numbers as "learned".

----------------------------------------------------------------------
v0.4 — ONLY SIGNALS A BANK APP IS ACTUALLY ALLOWED TO READ
----------------------------------------------------------------------
v0.3 relied on inputs that Android, iOS, Google Play or NPCI do not give
a UPI / bank app. They are REMOVED, not just down-weighted:

  urgency_keywords      needs the content of messages or the call
  kyc_link_clicked      needs browsing / SMS history from other apps
  call_duration_gt_15m  the app cannot know when a call began if it was
                        opened mid-call (call log is not available)
  caller_in_contacts    needs the caller's number (READ_CALL_LOG, which
                        Play only grants to dialers) plus the contact list
  rushed_pin_entry      the UPI PIN pad belongs to NPCI's Common Library;
                        the app only receives an encrypted credential
  is_collect_request    P2P collect was retired by NPCI on 1 Oct 2025;
    (P2P)               the signal now means MERCHANT collect only

voice_synth_score is kept as an OPTIONAL PARTNER INPUT (phone maker /
dialer). Normal apps cannot hear call audio on Android 10+ or iOS. No
tier may depend on it: see test "presets land in the same tier without
the voice input".

Every weighted signal must appear in SOURCES below with where it comes
from. The test suite fails if one does not.
"""

from __future__ import annotations

# ----------------------------------------------------------------------
# Score presentation
# ----------------------------------------------------------------------
# risk_score = SCORE_OFFSET + SCORE_FACTOR * logit, clamped to [0, 100].
# SCORE_FACTOR = 6.5 means ~4.5 score points per doubling of odds.
# SCORE_OFFSET = 50 means score 50 == even odds (logit 0).
SCORE_OFFSET = 50.0
SCORE_FACTOR = 6.5

# Prior log-odds of a coercion scam on an arbitrary UPI payment.
# -7.0 implies roughly 1 in 1100 payments. This is a DECLARED ASSUMPTION
# and should be replaced with the partner's observed base rate in pilot.
INTERCEPT = -7.0

# ----------------------------------------------------------------------
# Tier thresholds (on the 0-100 risk_score)
# ----------------------------------------------------------------------
T1 = 40.0   # Tier 0 -> Tier 1 (one question)
T2 = 75.0   # Tier 1 -> Tier 2 (coercion hold)
HYST = 5.0  # hysteresis band, in score points, to stop tier flicker

# Tier 2 additionally requires coercion context to be TRUE. A high score
# on its own never holds a payment. See router.py.

# One set of times, used everywhere (code, card, slides):
NUDGE_READ_SECONDS = 10        # Tier 1: card stays 10 s, then one tap
COOLING_PERIOD_MINUTES = 15    # Tier 2: hold length
# A Tier 2 hold can be cleared EARLY by the trusted contact the customer
# chose in advance + a bank check. That early clear is the "under 30 s"
# path; it is not a separate pause.
NUDGE_BUDGET_PER_REASON_HOURS = 24
FAILOPEN_TIMEOUT_MS = 250

# Hard ceiling on interruptions per user per day, regardless of how many
# distinct reason codes are available.
MAX_NUDGES_PER_USER_PER_DAY = 3

# ----------------------------------------------------------------------
# Weights, in log-odds
# ----------------------------------------------------------------------
# Negative weights are PROTECTIVE. A scorer that can only accuse is a
# scorer that eventually accuses everyone.
W = {
    # --- Payment (payer's own bank) ------------------------------------
    "is_new_payee":            1.10,
    "amount_z_gt_3":           1.30,
    "amount_z_gt_5":           1.95,   # grouped with above
    "balance_drain_gt_50pct":  1.25,
    "velocity_1h_gt_3":        0.90,
    "is_collect_request":      1.45,   # MERCHANT collect only (P2P retired)
    "odd_hour":                0.40,

    # --- Payee (network feeds: NPCI / RBI DPIP / DoT FRI / I4C) --------
    "payee_age_lt_1d":         1.70,
    "payee_age_lt_7d":         0.85,   # grouped with above
    "payee_fan_in_1h_gt_5":    1.30,   # many different senders this hour
    "payee_fri_very_high":     2.20,   # DoT Financial Fraud Risk Indicator
    "payee_fri_high":          1.40,   # grouped
    "payee_fri_medium":        0.70,   # grouped
    "payee_in_suspect_registry": 2.40, # I4C Central Suspect Registry
    "name_mismatch":           1.00,   # verified bank name != label shown

    # --- On the phone (inside the bank / UPI app) -----------------------
    "call_active":             0.95,
    "opened_during_call":      0.85,   # call-gated (Lock One)
    "control_x_call":          1.40,   # screen shared / remote app WHILE on a call (Lock One)
    "remote_access_app":       2.30,
    "screen_share":            2.05,   # grouped with above
    "paste_into_payee":        0.75,
    "rushed_entry":            1.15,   # amount/payee typed far faster than usual
    "started_from_link":       1.20,   # UPI intent launched from a messaging app
    "qr_from_image":           1.30,   # QR read from a saved image, not the camera

    # --- Protective context --------------------------------------------
    "payee_trusted":          -2.60,   # known >90d with repeat history
    "scheduled_payment":      -1.80,   # recurring / standing instruction
}

# Interaction terms. Value is multiplied by a continuous 0..1 input.
# OPTIONAL partner inputs only. Nothing in the tier logic depends on them.
W_INTERACTION = {
    "voice_synth_x_call":      1.50,   # * voice_synth_score, gated on call_active
    "doc_deepfake":            1.50,   # * doc_deepfake_score
}

# ----------------------------------------------------------------------
# Lock One — call-linked clues count ONLY while a call is live.
# ----------------------------------------------------------------------
# No call -> these contribute exactly zero. Not fewer points: none.
CALL_GATED = ("opened_during_call", "control_x_call", "voice_synth_x_call")

# ----------------------------------------------------------------------
# Mutual-exclusion groups — no double counting
# ----------------------------------------------------------------------
# Within a group only the single strongest fired signal contributes.
# Declared strongest-first.
GROUPS = [
    ("payee_age_lt_1d", "payee_age_lt_7d"),
    ("amount_z_gt_5", "amount_z_gt_3"),
    ("remote_access_app", "screen_share"),
    ("payee_fri_very_high", "payee_fri_high", "payee_fri_medium"),
]

# ----------------------------------------------------------------------
# Lock Two — coercion context, the Tier 2 gate
# ----------------------------------------------------------------------
# A CONJUNCTION, deliberately: a live call AND a mechanism of control
# AND the payment being unusual. Miss one and it only asks.
COERCION_REQUIRES_LIVE_CHANNEL = ("call_active",)
COERCION_CONTROL_SIGNALS = (
    "remote_access_app",
    "screen_share",
)
COERCION_ANOMALY_SIGNALS = (
    "is_new_payee",
    "payee_age_lt_1d",
    "amount_z_gt_3",
    "amount_z_gt_5",
    "balance_drain_gt_50pct",
    "rushed_entry",
)

# Data-quality: signals that, when missing, must be surfaced rather than
# silently read as "safe".
QUALITY_CRITICAL = ("amount_zscore", "payee_age_days", "call_active")

# ----------------------------------------------------------------------
# Where every signal comes from. If it is not here, it is not scored.
# ----------------------------------------------------------------------
PHONE, BANK, NETWORK, PARTNER = "phone", "bank", "network", "partner"

SOURCES = {
    "is_new_payee":           (BANK,    "payer bank's own payee history"),
    "amount_z_gt_3":          (BANK,    "payer bank: amount vs this user's 30-day history"),
    "amount_z_gt_5":          (BANK,    "payer bank: amount vs this user's 30-day history"),
    "balance_drain_gt_50pct": (BANK,    "payer bank: share of available balance"),
    "velocity_1h_gt_3":       (BANK,    "payer bank: outgoing payments this hour"),
    "is_collect_request":     (BANK,    "UPI message type (merchant collect)"),
    "odd_hour":               (BANK,    "payment timestamp vs user's usual hours"),
    "payee_age_lt_1d":        (NETWORK, "beneficiary account age via NPCI / RBI DPIP"),
    "payee_age_lt_7d":        (NETWORK, "beneficiary account age via NPCI / RBI DPIP"),
    "payee_fan_in_1h_gt_5":   (NETWORK, "distinct senders to this payee this hour via NPCI / DPIP"),
    "payee_fri_very_high":    (NETWORK, "DoT Financial Fraud Risk Indicator on the linked mobile number"),
    "payee_fri_high":         (NETWORK, "DoT Financial Fraud Risk Indicator on the linked mobile number"),
    "payee_fri_medium":       (NETWORK, "DoT Financial Fraud Risk Indicator on the linked mobile number"),
    "payee_in_suspect_registry": (NETWORK, "I4C Central Suspect Registry"),
    "name_mismatch":          (NETWORK, "verified core-banking name (NPCI, shown before PIN since 30 Jun 2025)"),
    "call_active":            (PHONE,   "TelephonyManager call state (READ_PHONE_STATE) / AudioManager mode / iOS CXCallObserver - yes/no only, no number"),
    "opened_during_call":     (PHONE,   "call state at the moment the app was opened"),
    "control_x_call":         (PHONE,   "screen_share or remote_access_app AND call_active"),
    "remote_access_app":      (PHONE,   "installed / enabled-accessibility check; Play allows this for dedicated banking & wallet apps, for security"),
    "screen_share":           (PHONE,   "Android 15 screen-recording callback / virtual-display check / iOS UIScreen.isCaptured"),
    "paste_into_payee":       (PHONE,   "paste event on the app's own payee / amount field"),
    "rushed_entry":           (PHONE,   "typing rhythm on the app's own amount / payee screen (NOT the PIN pad)"),
    "started_from_link":      (PHONE,   "UPI intent launched by another app (referrer)"),
    "qr_from_image":          (PHONE,   "QR decoded from a gallery image instead of the camera"),
    "payee_trusted":          (BANK,    "payer bank's own payee history"),
    "scheduled_payment":      (BANK,    "standing instruction / autopay"),
    "voice_synth_x_call":     (PARTNER, "OPTIONAL: phone maker / dialer scam detection. Apps cannot hear call audio."),
    "doc_deepfake":           (PARTNER, "OPTIONAL: document check, if a partner supplies it"),
}

# Inputs that must never be scored again. The tests assert this.
NOT_AVAILABLE_TO_APPS = (
    "urgency_keywords",
    "kyc_link_clicked",
    "call_duration_gt_15m",
    "caller_in_contacts",
    "rushed_pin_entry",
)

RULESET_VERSION = "rudra-scorecard-0.4.0"
