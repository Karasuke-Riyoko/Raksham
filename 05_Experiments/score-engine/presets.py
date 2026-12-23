"""
RUDRA — the demo presets, as data. All synthetic. No real person, account
or phone number appears anywhere in this file.

Every field below is something a bank / UPI app can actually read
(see config.SOURCES). Nothing here needs call audio, the call log, the
contact list, messages, or the UPI PIN pad.

  A  Rent to a known landlord          -> silent
  B  Fake refund QR (known scam type)  -> one question
  C  Electricity-cutoff call           -> 15-minute hold
     C is on NO scam list: no DoT FRI flag, not in the I4C Suspect
     Registry, no name mismatch. It is caught on shape alone.

LOCK_TWO_CHECK is the slide 5 claim: a very high score with no live call
is still only asked about.
"""

PRESET_A = {
    "event_id": "demo-a",
    "timestamp": "2026-10-11T10:15:00Z",
    "user_id": "asha",
    "amount": 18000.0,
    "amount_zscore": 0.2,
    "is_new_payee": False,
    "payee_age_days": 430.0,
    "payee_trusted": True,
    "txn_hour": 10,
    "velocity_1h": 0,
    "balance_drain_ratio": 0.22,
    "scheduled_payment": True,
    "payee_fri_risk": "none",
    "payee_in_suspect_registry": False,
    "name_mismatch": False,
    "call_active": False,
    "remote_access_app": False,
    "screen_share": False,
    "paste_into_payee": False,
    "entry_s": 7.8,
    "entry_baseline_s": 8.0,
}

# A caller posing as a shopping-app refund desk sends a QR on WhatsApp:
# "scan this to receive your Rs 9,999 refund". She is on the call, opens
# the UPI app, and scans the QR from the saved picture. No screen share.
PRESET_B = {
    "event_id": "demo-b",
    "timestamp": "2026-10-11T16:40:00Z",
    "user_id": "asha",
    "amount": 9999.0,
    "amount_zscore": 1.6,
    "is_new_payee": True,
    "payee_age_days": 3.0,
    "payee_trusted": False,
    "txn_hour": 16,
    "velocity_1h": 0,
    "balance_drain_ratio": 0.18,
    "is_collect_request": False,        # P2P collect no longer exists
    "scheduled_payment": False,
    "payee_fri_risk": "medium",         # known scam type: number already reported
    "payee_in_suspect_registry": False,
    "name_mismatch": True,              # "refund desk" label, a person's bank name
    "call_active": True,
    "opened_during_call": True,
    "remote_access_app": False,
    "screen_share": False,
    "paste_into_payee": False,
    "qr_from_image": True,
    "entry_s": 6.0,
    "entry_baseline_s": 8.0,
}

# "Your electricity will be cut in 30 minutes." She is told to share her
# screen, opens the UPI app mid-call, and types the amount being read to her.
PRESET_C = {
    "event_id": "demo-c",
    "timestamp": "2026-10-11T20:05:00Z",
    "user_id": "asha",
    "amount": 46000.0,
    "amount_zscore": 4.1,
    "is_new_payee": True,
    "payee_age_days": 0.3,
    "payee_trusted": False,
    "txn_hour": 20,
    "velocity_1h": 0,
    "balance_drain_ratio": 0.62,
    "is_collect_request": False,
    "scheduled_payment": False,
    "payee_fri_risk": "none",           # on no scam list
    "payee_in_suspect_registry": False, # on no scam list
    "name_mismatch": False,
    "call_active": True,
    "opened_during_call": True,
    "remote_access_app": False,
    "screen_share": True,
    "paste_into_payee": False,
    "entry_s": 3.0,
    "entry_baseline_s": 8.0,
    # voice_synth_score deliberately absent: it is an optional partner
    # input and the demo must work without it.
}

# Slide 5: a payment from a WhatsApp link to a brand-new account that many
# people paid this hour, 6x her usual amount, 90% of her balance - but NO
# live call. Scores above 75 and is still only asked about (Lock Two).
LOCK_TWO_CHECK = {
    "event_id": "lock-two",
    "timestamp": "2026-10-11T21:30:00Z",
    "user_id": "ravi",
    "amount": 240000.0,
    "amount_zscore": 6.0,
    "is_new_payee": True,
    "payee_age_days": 0.5,
    "payee_trusted": False,
    "txn_hour": 21,
    "velocity_1h": 4,
    "balance_drain_ratio": 0.9,
    "payee_fan_in_1h": 9,
    "payee_fri_risk": "none",
    "payee_in_suspect_registry": False,
    "name_mismatch": False,
    "call_active": False,
    "remote_access_app": False,
    "screen_share": False,
    "paste_into_payee": True,
    "started_from_link": True,
    "entry_s": 3.0,
    "entry_baseline_s": 8.0,
}

# Slide 7's card: "Papa, I'm in hospital" - a caller sends a clinic UPI ID.
# On a call, app opened mid-call, first-time payee, much more than usual,
# and the verified bank name is a person, not a clinic. No screen share.
CARD_EXAMPLE = {
    "event_id": "card-slide-7",
    "timestamp": "2026-10-11T19:10:00Z",
    "user_id": "asha",
    "amount": 25000.0,
    "amount_zscore": 3.4,
    "is_new_payee": True,
    "payee_age_days": 5.0,          # a fresh mule account
    "payee_trusted": False,
    "txn_hour": 19,
    "velocity_1h": 0,
    "balance_drain_ratio": 0.35,
    "payee_fri_risk": "none",
    "payee_in_suspect_registry": False,
    "name_mismatch": True,
    "call_active": True,
    "opened_during_call": True,
    "remote_access_app": False,
    "screen_share": False,
    "entry_s": 6.5,
    "entry_baseline_s": 8.0,
}

ALL = {"A": PRESET_A, "B": PRESET_B, "C": PRESET_C}
EXPECTED_TIER = {"A": 0, "B": 1, "C": 2}
