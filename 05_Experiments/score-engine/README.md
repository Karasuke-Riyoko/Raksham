# Rudra — risk score calculator (v0.4)

A working, explainable scoring engine for Rudra, the payment-coercion
detector. Pure Python, no model files, no training step, no dependencies
required to run.

```
python3 run_demo.py        # the three demo presets + the checks quoted on the slides
python3 test_scorecard.py  # 39 tests
python3 bench.py           # latency
```

## What changed in v0.4 — only signals a bank app can actually read

v0.3 scored inputs that Android, iOS, Google Play or NPCI do not give a
UPI / bank app. Once those were removed, the electricity-cutoff demo fell
from 84 to 59 and lost its hold. v0.4 rebuilds the signal set so that
every clue has a source the app is allowed to read.

| Removed | Why it is not available |
|---|---|
| `voice_synth_score` as a core signal | Apps cannot hear call audio on Android 10+ or iOS. Kept only as an **optional partner input** (phone maker / dialer). No tier depends on it — tested. |
| `rushed_pin_entry` | The UPI PIN pad belongs to NPCI's Common Library. The app only receives an encrypted credential. |
| `caller_in_contacts` | Needs the caller's number (`READ_CALL_LOG`, which Play grants only to dialers and a few listed exceptions) plus the contact list. |
| `call_duration_gt_15m` | The app cannot know when a call began if it was opened mid-call. |
| `urgency_keywords`, `kyc_link_clicked` | Need the content of messages or browsing in other apps. |
| P2P `is_collect_request` | NPCI retired P2P collect on 1 Oct 2025. The signal now means merchant collect only. |

| Added | Source |
|---|---|
| `opened_during_call` | Call state when the app was opened (yes/no only) |
| `control_x_call` | Screen shared or remote app **while** a call is live |
| `rushed_entry` | Typing rhythm on the app's own amount / payee screen — not the PIN pad |
| `started_from_link` | UPI intent launched from another app |
| `qr_from_image` | QR read from a saved picture instead of the camera |
| `payee_fan_in_1h_gt_5` | Distinct senders to this payee in the last hour (NPCI / RBI DPIP) |
| `payee_fri_*` | DoT Financial Fraud Risk Indicator on the linked mobile number |
| `payee_in_suspect_registry` | I4C Central Suspect Registry |
| `name_mismatch` | Verified core-banking name, shown before PIN since 30 Jun 2025 |

`config.SOURCES` lists every scored signal with where it comes from. The
test suite fails if a weighted signal has no declared source, or if
anything from `config.NOT_AVAILABLE_TO_APPS` is scored again.

## How the score is built

Every signal carries a weight **in log-odds**, not arbitrary points.

```
logit      = INTERCEPT + Σ contributions
p_fraud    = sigmoid(logit)                        # probability
risk_score = clamp(50 + 6.5 × logit, 0, 100)       # what policy routes on
```

This is a FICO-style scorecard: points are a linear rescaling of
log-odds. It is already a logistic regression, with coefficients set by
hand. When labelled data arrives, `calibrate.py` refits the same feature
vector and you replace a dict.

## The two locks

**Lock One — call-linked clues count only while a call is live.**
`opened_during_call`, `control_x_call` and the optional voice score are
worth exactly zero with no live call. Not fewer points: none.

**Lock Two — a hold needs three things at once.** A live call **and** a
mechanism of control (screen share or remote-access app) **and** an
abnormal payment. Miss one and it only asks. Tested: a payment from a
WhatsApp link to a brand-new account, 6× the usual amount, 90% of the
balance, with no live call, scores **78** and is still only asked about.

**Protective weights.** `payee_trusted` and `scheduled_payment` carry
negative weights. A scorer that can only accuse eventually accuses
everyone.

## One set of times

| Tier | What happens |
|---|---|
| 0 — under 40 | Nothing. |
| 1 — 40 to 74 | One question. The card stays 10 seconds, then one tap. |
| 2 — 75+ **and** Lock Two | 15-minute hold. Cleared early by the trusted contact she chose in advance, plus a bank check. |

## Measured (synthetic presets, v0.4)

| Preset | Score | Tier |
|---|---|---|
| A — rent to known landlord | 0.0 | 0 silent |
| B — fake refund QR (known scam type) | 48.4 | 1 one question |
| C — electricity cutoff (on no scam list) | 80.9 | 2 hold |
| C + optional partner voice score 0.85 | 89.2 | 2 hold |
| C with the call switched off | 60.1 | 1 one question |
| Lock Two check (no live call) | 78.0 | 1 one question |

Latency p95 **0.04 ms** over 5,000 events, compute only. Network,
serialization and feature lookups add to the end-to-end budget; the
150 ms figure on the slides is a **target** for the whole path, and the
250 ms fail-open timeout covers it.

## What this is not

The weights are **declared priors**, not fitted values. They encode
assumptions about Indian UPI coercion scams and have not been validated
against labelled outcomes. Say this plainly to judges. Never describe
them as "learned".

Preset C is not "held out from training" — nothing is trained yet. The
true claim is narrower and still strong: C matches **no known-scam list**
(no DoT FRI flag, not in the I4C Suspect Registry, no name mismatch) and
is caught on the shape of the session alone.

No public dataset carries `call_active`, `screen_share` or the other
session signals, so they cannot be fitted from PaySim or IEEE-CIS today.
What *can* be validated now is behaviour: the locks hold, protective
signals protect, the budget binds, nothing double-counts, and no
unavailable input is ever scored. That is what the test suite shows.

The detection-rate figures on the slides (known scams, unseen scams,
false pauses) are **targets** for the finale, not results.

`is_automated_block_authorized` is always `False`.

## Files

| file | role |
|---|---|
| `config.py` | all weights, thresholds, times and signal sources — single source of truth |
| `schemas.py` | request/response contract — freeze this first |
| `scorecard.py` | the calculator: features → logit → score |
| `router.py` | score → tier, with Lock Two, the attention budget and hysteresis |
| `reasons.py` | signal → plain English + Hindi; the whole product surface |
| `presets.py` | the demo scenarios + the Lock Two check (all synthetic) |
| `calibrate.py` | refit weights when labelled data exists |
| `test_scorecard.py` | 39 tests |
| `bench.py` | latency |
