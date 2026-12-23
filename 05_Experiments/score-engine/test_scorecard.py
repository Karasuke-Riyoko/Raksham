"""
RUDRA — test suite.

Covers the blueprint's section 13 checklist plus the behaviours that
make or break this design: the coercion gate, the voice-interaction
gate, no double counting, and the nudge budget.

Run:  python3 test_scorecard.py
"""

from __future__ import annotations

import config as cfg
import presets
from router import PolicyState, route
from scorecard import coercion_context, derive, score

PASS, FAIL = [], []


def check(name: str, cond: bool, detail: str = "") -> None:
    (PASS if cond else FAIL).append(name)
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}" + (f"  -- {detail}" if detail else ""))


def base(**kw) -> dict:
    ev = {
        "event_id": "t", "timestamp": "2026-10-11T12:00:00Z", "user_id": "u",
        "amount": 5000.0, "amount_zscore": 0.0, "is_new_payee": False,
        "payee_age_days": 400.0, "txn_hour": 12, "velocity_1h": 0,
        "balance_drain_ratio": 0.1, "call_active": False,
        "entry_s": 8.0, "entry_baseline_s": 8.0,
        "payee_fri_risk": "none",
    }
    ev.update(kw)
    return ev


def tier_of(ev: dict, state: PolicyState | None = None) -> int:
    return route(score(ev), ev, state or PolicyState())["tier"]


print("\n--- blueprint section 13 checklist " + "-" * 36)

# 1. normal recurring payment to a known receiver -> low
check("recurring payment to known payee scores low",
      tier_of(base(payee_trusted=True, scheduled_payment=True)) == 0)

# 2. new receiver + amount far above baseline -> medium, NOT a hold
ev = base(is_new_payee=True, payee_age_days=200.0, amount_zscore=6.0,
          amount=150000.0, balance_drain_ratio=0.55)
t = tier_of(ev)
check("new payee + huge amount, no coercion -> never Tier 2", t < 2,
      f"tier={t} score={score(ev)['risk_score']}")

# 3. a single clue alone -> low, not automatic fraud
for clue in ("call_active", "screen_share", "paste_into_payee", "started_from_link", "qr_from_image"):
    ev = base(**{clue: True})
    check(f"{clue} alone stays Tier 0", tier_of(ev) == 0,
          f"score={score(ev)['risk_score']}")

# 4. missing history / unavailable feed -> warning, not treated as clean
sc = score({"event_id": "t", "timestamp": "x", "user_id": "u", "amount": 100.0})
check("missing fields produce data-quality warnings",
      len(sc["data_quality_warnings"]) >= 3,
      f"{len(sc['data_quality_warnings'])} warnings")

# 5. many rapid transfers -> elevated
lo = score(base())["risk_score"]
hi = score(base(velocity_1h=9, is_new_payee=True))["risk_score"]
check("velocity raises the score", hi > lo, f"{lo} -> {hi}")

# 6. duplicate event submitted twice -> identical result
a, b = score(presets.PRESET_C), score(presets.PRESET_C)
check("scoring is deterministic / idempotent",
      a["risk_score"] == b["risk_score"] and a["logit"] == b["logit"])

# 7. boundary scores map correctly
st = PolicyState()
check("threshold boundaries are exact",
      cfg.T1 == 40.0 and cfg.T2 == 75.0)

# 8. legitimate unusual activity -> handled without a hold
ev = base(is_new_payee=True, payee_age_days=0.5, amount_zscore=5.5,
          amount=200000.0, balance_drain_ratio=0.7, call_active=False)
t = tier_of(ev)
check("house deposit to brand-new payee, no call -> no hold", t < 2,
      f"tier={t} score={score(ev)['risk_score']}")


print("\n--- design invariants " + "-" * 49)

# the coercion gate
ev = presets.LOCK_TWO_CHECK
sc = score(ev)
check("very high score with NO live call cannot reach Tier 2 (slide 5)",
      sc["risk_score"] > cfg.T2 and route(sc, ev, PolicyState())["tier"] == 1,
      f"score={sc['risk_score']} coercion={sc['coercion_context']}")

# the voice interaction gate -- the bad-headset problem
no_call = score(base(voice_synth_score=0.95))
check("synthetic voice with no live call contributes exactly zero",
      no_call["logit"] == cfg.INTERCEPT,
      f"logit={no_call['logit']}")
check("...and says so in data quality",
      any("no live call" in w for w in no_call["data_quality_warnings"]))

with_call = score(base(voice_synth_score=0.95, call_active=True))
check("synthetic voice during a live call does contribute",
      with_call["logit"] > no_call["logit"] + 2.0)

# no double counting
sc = score(base(remote_access_app=True, screen_share=True))
fired = [c["signal"] for c in sc["contributions"]]
check("remote-access and screen-share do not both count",
      not ("remote_access_app" in fired and "screen_share" in fired),
      f"fired={fired}")

sc = score(base(amount_zscore=7.0))
fired = [c["signal"] for c in sc["contributions"]]
check("amount bands do not stack",
      not ("amount_z_gt_3" in fired and "amount_z_gt_5" in fired))

sc = score(base(payee_fri_risk="very_high"))
fired = [c["signal"] for c in sc["contributions"] if c["signal"].startswith("payee_fri")]
check("only one DoT FRI band counts", fired == ["payee_fri_very_high"], f"fired={fired}")

# protective signals actually protect
known = score(base(call_active=True, is_new_payee=True, payee_trusted=True))["risk_score"]
unknown = score(base(call_active=True, is_new_payee=True))["risk_score"]
check("a trusted payee lowers the score", known < unknown,
      f"{unknown} -> {known}")

# nudge budget
st = PolicyState()
ev = presets.PRESET_B
first = route(score(ev), ev, st)
second = route(score(ev), ev, st)
check("same reason is not shown twice inside the budget window",
      first["tier"] == 1 and second["tier"] == 0,
      f"{first['tier']} then {second['tier']}")

# exposure is separate from risk
sc_small = score(base(amount=100.0, is_new_payee=True, payee_age_days=0.1))
sc_big = score(base(amount=500000.0, is_new_payee=True, payee_age_days=0.1))
check("amount does not inflate the risk score itself",
      sc_small["risk_score"] == sc_big["risk_score"],
      f"{sc_small['risk_score']} == {sc_big['risk_score']}")
check("...but exposure scales with amount",
      sc_big["exposure"] > sc_small["exposure"] * 100)

# block authorisation is always off
out = route(score(presets.PRESET_C), presets.PRESET_C, PolicyState())
check("automated block is never authorised in the prototype",
      out["is_automated_block_authorized"] is False)

# presets land where intended
for k, want in presets.EXPECTED_TIER.items():
    got = tier_of(presets.ALL[k])
    check(f"preset {k} -> Tier {want}", got == want, f"got Tier {got}")



print("\n--- v0.4: only what a bank app is allowed to read " + "-" * 21)

# every weighted signal declares where it comes from
undeclared = [k for k in list(cfg.W) + list(cfg.W_INTERACTION) if k not in cfg.SOURCES]
check("every scored signal has a declared source", not undeclared, f"missing={undeclared}")

# nothing from the blocked list is scored any more
leaked = [k for k in cfg.NOT_AVAILABLE_TO_APPS if k in cfg.W or k in cfg.W_INTERACTION]
check("no blocked input is scored (call audio, call log, contacts, PIN pad, messages)",
      not leaked, f"leaked={leaked}")

# the voice check is optional: tiers do not depend on it
for k, req in presets.ALL.items():
    with_voice = dict(req, voice_synth_score=0.85)
    without = dict(req); without.pop("voice_synth_score", None)
    check(f"preset {k} lands in the same tier with or without the voice input",
          tier_of(with_voice) == tier_of(without),
          f"{tier_of(without)} vs {tier_of(with_voice)}")

# Lock One: call-linked clues are worth exactly zero without a call
ev = base(opened_during_call=True, screen_share=True)
fired = [c["signal"] for c in score(ev)["contributions"]]
check("Lock One: no call -> call-linked clues contribute nothing",
      "opened_during_call" not in fired and "control_x_call" not in fired, f"fired={fired}")

# slide 10: switch the call off on the electricity scam -> it only asks
off = dict(presets.PRESET_C, call_active=False, opened_during_call=False)
sc_off = score(off)
check("slide 10: preset C with the call switched off drops to Tier 1",
      tier_of(off) == 1 and not sc_off["coercion_context"],
      f"score={sc_off['risk_score']}")

# preset C is on no scam list
c = presets.PRESET_C
check("preset C matches no known-scam list",
      c["payee_fri_risk"] == "none" and not c["payee_in_suspect_registry"]
      and not c["name_mismatch"])

# P2P collect is gone; presets do not use it
check("no preset relies on a collect request",
      not any(r.get("is_collect_request") for r in presets.ALL.values()))

# every question the card can ask exists in Hindi too (slide 10: "one question in Hindi")
import reasons as rs
missing_hi = [k for k in rs.NUDGE_QUESTION if k not in rs.NUDGE_QUESTION_HI]
check("every nudge question has a Hindi version", not missing_hi, f"missing={missing_hi}")
out_b = route(score(presets.PRESET_B), presets.PRESET_B, PolicyState())
check("preset B asks its question in Hindi too", bool(out_b.get("question_hi")), out_b.get("question_hi", ""))

# slide 7's card is what the engine really shows
out_card = route(score(presets.CARD_EXAMPLE), presets.CARD_EXAMPLE, PolicyState())
check("slide 7 card: one question, about the amount, in English and Hindi",
      out_card["tier"] == 1 and out_card["reasons"][0]["code"] == "amount_z_gt_3" and bool(out_card.get("question_hi")),
      f"tier={out_card['tier']} score={out_card['risk_score']} q={out_card.get('question')}")

print("\n" + "=" * 74)
print(f"{len(PASS)} passed, {len(FAIL)} failed")
if FAIL:
    for f in FAIL:
        print(f"  FAILED: {f}")
print("=" * 74)
