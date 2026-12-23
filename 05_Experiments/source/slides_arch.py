"""Rudra architecture pages (3) + disclosure appendix — corrected copy (v2)."""
from base import chrome, chrome_leaf, foot, page


def afoot(kicker, lines=1):
    rule = 569 if lines == 1 else 550
    top = 577 if lines == 1 else 558
    return foot(kicker, top=top, rule=rule)


def a1():
    # ---- one legible end-to-end system diagram (brief: architecture item 1) ----
    zones = [(58, 290, "On the phone · inside her bank app"), (392, 320, "At the bank"), (756, 306, "Shared feeds and people")]
    h = ""
    for x, w, lab in zones:
        h += f"""<div style="position:absolute;left:{x}px;top:180px;width:{w}px;height:276px;border:1px dashed var(--rule2);border-radius:12px"></div>
          <div class="cap" style="position:absolute;left:{x + 12}px;top:189px;color:var(--acc2);font-size:9.5px">{lab}</div>"""

    def box(x, y, w, hh, title, body, accent=False, fill="fillB"):
        bc = "var(--acc2)" if accent else "var(--rule2)"
        tc = "var(--acc2)" if accent else "var(--ink)"
        return f"""<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{hh}px;border:1px solid {bc};border-radius:8px;background:var(--{fill});padding:7px 10px">
          <div style="font:650 12.4px/1.15 Inter;color:{tc}">{title}</div>
          <div style="margin-top:3px;font:400 10.1px/1.38 Inter;color:var(--body)">{body}</div></div>"""

    # phone column (inner x 70..336)
    h += box(70, 210, 266, 40, "Pay tapped", "She starts a payment in her bank or UPI app", fill="fillA")
    h += box(70, 262, 266, 80, "Phone checks — opt-in, works offline",
             "Call on · screen shared · remote app · typing rhythm · link or saved-QR start. Sends yes/no flags only.")
    h += box(70, 354, 266, 42, "Card or hold", "One question for 10 s · or a 15-minute hold", fill="fillA")
    h += box(70, 406, 266, 44, "NPCI PIN screen", "The PIN pad stays NPCI’s. Rudra never sees it")
    # bank column (inner x 404..700)
    h += box(404, 210, 296, 52, "Bank data", "Her past payees, usual amounts and balance", fill="fillA")
    h += box(404, 276, 296, 80, "Scoring service",
             "One score out of 100 + a plain reason. Two locks decide: silent, ask, or hold. Target under 150 ms; steps aside at 250 ms.",
             accent=True, fill="card2")
    h += box(404, 370, 296, 60, "Evidence log", "Score, reason and scrambled payee ID, kept one year in India. Same reason she was shown.", fill="fillA")
    # feeds column (inner x 768..1050)
    h += box(768, 210, 282, 76, "Payee feeds",
             "NPCI / RBI DPIP: account age, payers this hour · DoT Fraud Risk Indicator · I4C Suspect Registry")
    h += box(768, 300, 282, 66, "Fraud officer", "Reviews odd cases grouped by Isolation Forest. Approves every change.", accent=True, fill="card2")
    h += box(768, 380, 282, 60, "Partner banks · I4C", "New scam shapes in under 4 hours. Patterns only, never customer data.", fill="fillA")

    # arrows (SVG overlay)
    paths = [
        "M203 250 L203 260",                    # pay -> phone checks
        "M336 300 L402 300",                    # phone flags -> scoring
        "M404 342 L372 342 L372 375 L338 375",  # decision -> card / hold
        "M203 396 L203 404",                    # card -> PIN
        "M552 262 L552 274",                    # bank data -> scoring
        "M768 248 L740 248 L740 292 L702 292",  # feeds -> scoring
        "M552 356 L552 368",                    # scoring -> evidence log
        "M700 404 L726 404 L726 333 L766 333",  # odd cases -> officer
        "M909 366 L909 378",                    # officer -> partner banks / I4C
    ]
    svg = '<svg style="position:absolute;left:0;top:0" width="1120" height="630"><defs><marker id="ah" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#6E552C"/></marker></defs>'
    for d in paths:
        svg += f'<path d="{d}" fill="none" stroke="#6E552C" stroke-width="1.3" marker-end="url(#ah)"/>'
    svg += "</svg>"
    h += svg
    h += """<div style="position:absolute;left:58px;top:466px;width:600px;font:400 11px/1.5 Inter;color:var(--muted)"><b style="font-weight:650;color:var(--ink3)">Data boundary:</b> the phone sends yes/no flags — never audio, caller numbers, contacts or messages. Nothing leaves the bank with a name on it.</div>
      <div style="position:absolute;left:692px;top:466px;width:370px;font:400 11px/1.5 Inter;color:var(--muted)"><b style="font-weight:650;color:var(--ink3)">Nothing teaches itself.</b> A person signs off on every change before any bank sees it.</div>"""
    body = chrome(3, 0, "Architecture · 1 of 3") + '<h1 style="top:86px;font-size:34px;max-width:1000px">Two halves. One on the phone, one at the bank.</h1>' + h + afoot(
        'Each half sees only a piece. <b>Neither one, on its own, can decide anything.</b>')
    return page(body)


def a2():
    zones = [
        ("caps", "Stays on the phone",
         "Opt-in, inside her bank app: call on (scams run on live calls) · screen shared (remote control) · typing rhythm (rushed by a caller) · link or saved-QR start (lures arrive in chat)"),
        ("capa", "Goes to the bank",
         "A score out of 100 and its plain reason (so every decision can be explained) · the receiver’s ID, scrambled, kept one year in India for complaints"),
        ("capd", "Never taken at all",
         "Call audio and the caller’s number · messages, SMS, WhatsApp · the contact list · the UPI PIN · full account numbers"),
    ]
    h = ""
    for i, (c, t, d) in enumerate(zones):
        x = 58 + i * 345
        h += f'''<div style="position:absolute;left:{x}px;top:190px;width:315px">
          <div class="cap {c}" style="font-size:10.5px">{t}</div>
          <div style="margin-top:9px;font:400 11.7px/1.55 Inter;color:var(--body)">{d}</div></div>'''
    h += '<div style="position:absolute;left:58px;right:58px;top:298px;height:1px;background:var(--rule)"></div>'
    h += '<div class="cap" style="position:absolute;left:58px;top:314px;color:var(--ink3);font-size:10.5px">How the score is built</div>'
    steps = [
        ("01", "Add", "Each clue adds points. Starting weights are declared, refit from confirmed outcomes", False),
        ("02", "Subtract", "Familiar payee, standing instruction", False),
        ("03", "Lock one", "Call clues count only if a call is live. No call, no points", True),
        ("04", "Decide", "Under 40 nothing · 40–74 one question · 75+ to Lock two", False),
        ("05", "Lock two", "Live call AND screen control AND abnormal payment", True),
    ]
    for i, (n, t, d, on) in enumerate(steps):
        x = 58 + i * 204
        f = "fillA" if i % 2 == 0 else "fillB"
        h += f'''<div style="position:absolute;left:{x}px;top:335px;width:189px;height:122px;border-radius:9px;background:var(--{f});padding:13px 14px">
          <div class="num" style="color:var(--acc2);font-weight:600">{n}</div>
          <div style="margin-top:7px;font:650 15px/1 Inter;color:{'var(--acc2)' if on else 'var(--ink2)'}">{t}</div>
          <div style="margin-top:8px;font:400 11.1px/1.45 Inter;color:var(--body)">{d}</div></div>'''
        if i < 4:
            h += f'<div class="arrow" style="position:absolute;left:{x + 192}px;top:387px;font-size:12px">→</div>'
    rules = [
        ("The same thing never counts twice.", "A screen-share and a remote-control app are one problem seen two ways, so only one scores."),
        ("If we don’t know, we say so.", "A check that isn’t available is reported as missing, never read as “everything is fine.”"),
        ("Children are not profiled.", "Typing and habit clues are off for under-18 accounts (DPDP Act, s.9)."),
    ]
    for i, (b, d) in enumerate(rules):
        x = 58 + i * 345
        h += f'<div style="position:absolute;left:{x}px;top:470px;width:322px;font:400 11.6px/1.5 Inter;color:var(--body)"><b style="font-weight:650;color:var(--ink)">{b}</b> {d}</div>'
    body = chrome(3, 1, "Architecture · 2 of 3") + '<h1 style="top:84px">We take very little, and keep<br>almost none of it.</h1>' + h + afoot(
        'The reason shown to the customer is the same reason written into the bank’s records. '
        '<b>There is no second explanation invented afterwards.</b>', lines=2)
    return page(body)


def a3():
    speeds = [
        ("Instantly", "The system", "Stays quiet, asks one question, or holds for 15 minutes. A hold is not a block — the money is still hers.", False),
        ("Minutes", "A bank officer", "Sees odd payments grouped as one case. Sees the pattern only, never her messages, contacts or calls.", True),
        ("Under 4h", "The wider system", "Once approved, partner banks are warned through RBI’s DPIP. Confirmed mule accounts go to I4C’s Suspect Registry.", False),
    ]
    h = ""
    for i, (s, t, d, on) in enumerate(speeds):
        x = 58 + i * 345
        h += f'''<div style="position:absolute;left:{x}px;top:184px;width:322px">
          <div class="mono" style="font-weight:600;font-size:11px;color:var(--acc2);letter-spacing:.04em">{s}</div>
          <div style="margin-top:9px;font:650 15.5px/1 Inter;color:{'var(--acc2)' if on else 'var(--ink2)'}">{t}</div>
          <div style="margin-top:8px;font:400 11.6px/1.5 Inter;color:var(--body)">{d}</div></div>'''
    rows = [
        ("Stolen in transit", "Scrambled the whole way, and it carries no names"),
        ("A bank employee misuses access", "Only approved staff open cases; every look is logged"),
        ("A fraudster makes the phone lie", "Bank checks still run; Play Integrity flags tampering"),
        ("Teaching us to ignore him", "Only an officer can approve a change, and each is signed"),
        ("Splitting into small amounts", "We count payments across the hour, not one at a time"),
        ("Scammer hangs up before she pays", "It still asks: new payee and drain still score"),
        ("An honest payee is reported", "Reports go to an officer. Nothing is frozen on a tap"),
        ("Bias against slow or older users", "Each person is compared only with their own habits"),
    ]
    tr = ""
    for i, (a, b) in enumerate(rows):
        sep = "border-top:1px solid var(--rule);" if i else ""
        tr += f'''<div style="display:flex;{sep}padding:4px 0">
          <div style="width:205px;font:400 10.9px/1.4 Inter;color:var(--ink3)">{a}</div>
          <div style="flex:1;font:400 10.9px/1.4 Inter;color:var(--ink2)">{b}</div></div>'''
    h += f'''
      <div class="box" style="position:absolute;left:58px;top:292px;width:540px;height:244px;padding:15px 18px;border-radius:14px">
        <div class="cap" style="color:var(--acc2);font-size:10.5px;margin-bottom:6px">What could go wrong, and what stops it</div>{tr}</div>
      <div class="box" style="position:absolute;left:623px;top:292px;width:439px;height:244px;padding:15px 18px;border-radius:14px">
        <div class="cap" style="color:var(--acc2);font-size:10.5px">If we get it wrong</div>
        <div style="margin-top:12px;font:400 11.6px/1.5 Inter;color:var(--body)"><b style="font-weight:650;color:var(--ink)">Our server is slow or down.</b> The bank half steps aside in 250 ms; the phone half still runs and can still ask. We never stop a payment by failing.</div>
        <div style="margin-top:9px;font:400 11.6px/1.5 Inter;color:var(--body)"><b style="font-weight:650;color:var(--ink)">We ask a question we shouldn’t have.</b> One tap after 10 seconds and it’s gone. It won’t ask again for that reason today.</div>
        <div style="margin-top:9px;font:400 11.6px/1.5 Inter;color:var(--body)"><b style="font-weight:650;color:var(--ink)">We hold a real emergency.</b> The contact she chose in advance plus the bank clear it in under 30 seconds (a bank call-back if she set none), with the reason on record.</div>
        <div style="margin-top:9px;font:400 11.6px/1.5 Inter;color:var(--body)"><b style="font-weight:650;color:var(--ink)">We miss a scam.</b> Her 1930 report reaches the bank; an officer turns it into a new shape, shared with partner banks in under 4 hours.</div>
      </div>'''
    body = chrome(3, 2, "Architecture · 3 of 3") + '<h1 style="top:84px">A person is in charge of anything<br>that matters.</h1>' + h + afoot(
        'Rudra can be wrong about a payment. <b>It can never be wrong quietly, never stop an honest one, and never change '
        'its own mind without a person signing for it.</b>', lines=2)
    return page(body)


def appendix():
    def col(x, w, blocks):
        out = f'<div style="position:absolute;left:{x}px;top:{TOP}px;width:{w}px">'
        for i, (t, items) in enumerate(blocks):
            out += f'<div class="cbox" style="{"margin-top:10px;" if i else ""}">'
            out += f'<div class="cap" style="color:var(--acc2);font-size:9.5px">{t}</div>'
            for it in items:
                out += f'<div style="margin-top:4px;font:400 9.9px/1.4 Inter;color:var(--body)">{it}</div>'
            out += '</div>'
        return out + "</div>"

    TOP = 186
    left = [
        ("AI use", [
            "Generative AI assistants, including Claude (Anthropic) and Google Antigravity, helped with copy editing, slide layout, code, research and synthetic test scenarios. The team reviewed and edited all of it, and owns every claim.",
            "This covers the Round 1 PDF. Tools used at the finale will be added to this list then.",
        ]),
        ("Data", [
            "Every demo case is synthetic. No real customer, account or phone number is used anywhere.",
            "Public datasets planned: PaySim (CC BY-SA 4.0) and IEEE-CIS Fraud Detection (Kaggle competition terms). Anything added later will be synthetic, public or consented, and disclosed when used.",
        ]),
        ("Open-source software", [
            "Standard open-source libraries, including Python, FastAPI, Streamlit, scikit-learn and NumPy. Fonts: Inter, JetBrains Mono, Noto Sans Devanagari (SIL OFL).",
        ]),
    ]
    mid = [
        ("Where the numbers come from", [
            "<b>81, 48, 44, 0, 60, 78</b> — scores from our engine (score-engine v0.4) on synthetic presets. Weights are declared starting values, not trained.",
            "<b>Latency</b> — 0.04 ms p95 compute on a laptop; 150 ms end-to-end is a target.",
            "<b>₹22,495 crore, 9% digital arrest</b> — cyber fraud losses in 2025, MHA data, reported by ThePrint, 21 Feb 2026.",
        ]),
        ("Targets, not results", [
            "98% of payments silent · false holds under 0.1% · known scams over 94% · unseen scams over 72% · P95 under 150 ms · new scam shared in under 4 hours.",
        ]),
        ("Illustrative", [
            "The two-minute timeline (slide 3), the age-group stories (slide 2), the card and names (slide 7).",
        ]),
    ]
    right = [
        ("Rules and systems referenced", [
            "NPCI: P2P collect discontinued from 1 Oct 2025; verified payee names before PIN from 30 Jun 2025; UPI Common Library owns PIN entry.",
            "RBI: Authentication Directions 2025 (risk-based checks); Digital Payment Intelligence Platform (DPIP).",
            "DoT: Financial Fraud Risk Indicator (May 2025). I4C: Central Suspect Registry (Sept 2024).",
            "CERT-In Directions 2022 (logs kept in India). DPDP Act 2023 and DPDP Rules 2025 (consent, children, one-year log retention).",
            "RBI: payment data stored only in India (2018); IT outsourcing directions (2023) for any vendor component.",
            "Google Play: Call Log / SMS, package-visibility and Accessibility policies. Android 10+ blocks call-audio capture.",
        ]),
    ]
    h = col(58, 318, left) + col(401, 318, mid) + col(744, 318, right)
    body = chrome_leaf("Appendix · Disclosures and sources") + '<h1 style="top:84px;font-size:34px">What we used, and where<br>every number comes from.</h1>' + h + afoot(
        'Synthetic data only. <b>Every number is from our own engine, from a cited source, or labelled as a target.</b>', lines=1)
    return page(body)


ARCH = [a1, a2, a3]
