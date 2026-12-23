"""Run the three presets and print what a judge would see."""

from __future__ import annotations

import config as cfg
import presets
from router import PolicyState, route
from scorecard import score

BAR = "=" * 74


def show(key: str) -> int:
    req = presets.ALL[key]
    state = PolicyState()          # fresh user state per preset
    sc = score(req)
    out = route(sc, req, state)

    print(BAR)
    print(f"PRESET {key}  |  Rs {req['amount']:,.0f}  |  event {req['event_id']}")
    print(BAR)
    print(f"  risk_score   {out['risk_score']:>6.1f} / 100")
    print(f"  p_fraud      {out['p_fraud']:>6.4f}")
    print(f"  logit        {sc['logit']:>6.2f}")
    print(f"  coercion     {out['coercion_context']}")
    print(f"  exposure     Rs {out['exposure']:,.2f}")
    print(f"  TIER {out['tier']}  ->  {out['action'].upper()}")
    if out.get("question"):
        print(f"  asks:        \"{out['question']}\"")
        print(f"               \"{out['question_hi']}\"")
    if out.get("hold_minutes"):
        print(f"  hold:        {out['hold_minutes']} min, override via {out['override']}")
    if out.get("policy_note"):
        print(f"  note:        {out['policy_note']}")

    print("\n  what the user is told:")
    if not out["reasons"]:
        print("    (nothing - silent)")
    for r in out["reasons"]:
        print(f"    - {r['en']}")
        print(f"      {r['hi']}")

    print("\n  contribution breakdown (analyst view):")
    print(f"    {'signal':<26}{'log-odds':>10}{'points':>9}  source")
    print(f"    {'(intercept / base rate)':<26}{cfg.INTERCEPT:>10.2f}{cfg.INTERCEPT * cfg.SCORE_FACTOR:>9.1f}")
    for c in sc["contributions"]:
        print(f"    {c['signal']:<26}{c['log_odds']:>10.2f}{c['score_points']:>9.1f}  {c['source']}")

    if sc["data_quality_warnings"]:
        print("\n  data quality:")
        for w in sc["data_quality_warnings"]:
            print(f"    ! {w}")
    print(f"\n  latency {out['latency_ms']:.3f} ms\n")
    return out["tier"]


if __name__ == "__main__":
    ok = True
    for k in ("A", "B", "C"):
        got = show(k)
        want = presets.EXPECTED_TIER[k]
        if got != want:
            ok = False
            print(f"  >>> MISMATCH: preset {k} expected Tier {want}, got Tier {got}\n")
    print(BAR)
    print("THE CHECKS ON THE SLIDES")
    print(BAR)

    def line(label, req):
        sc = score(req)
        out = route(sc, req, PolicyState())
        print(f"  {label:<52} {sc['risk_score']:>5.1f}  Tier {out['tier']}  coercion={sc['coercion_context']}")
        return sc, out

    line("C  electricity cutoff (as shown)", presets.PRESET_C)
    line("C  + optional partner voice score 0.85", dict(presets.PRESET_C, voice_synth_score=0.85))
    line("C  with the call switched off (slide 10)",
         dict(presets.PRESET_C, call_active=False, opened_during_call=False))
    line("Lock Two check: no live call (slide 5)", presets.LOCK_TWO_CHECK)
    print()
    print(BAR)
    print("ALL PRESETS LAND IN THE INTENDED TIER" if ok else "TUNING NEEDED")
    print(BAR)
