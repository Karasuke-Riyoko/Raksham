"""Rudra pitch deck, 10 slides — corrected copy (v2, 11 Oct 2026)."""
from base import chrome, foot, page

N = 10


def s01():
    # Cover that also earns its slot: name, track, team, what it does, and the hook stat.
    # The phone card on the right is the real engine output for demo C (score 80.9, Tier 2).
    outcomes = [
        ("Stays silent", "Most payments. Nothing shown."),
        ("Asks one question", "A 10-second card, then one tap."),
        ("Holds 15 minutes", "Only with a live call, screen control and an odd payment."),
    ]
    oc = ""
    for i, (t, d) in enumerate(outcomes):
        x = 58 + i * 214
        hot = i == 2
        oc += f'''<div style="position:absolute;left:{x}px;top:382px;width:204px">
          <div class="mono" style="font-weight:600;font-size:12.5px;letter-spacing:.04em;color:{'var(--danger)' if hot else 'var(--body)'}">0{i + 1}</div>
          <div style="margin-top:8px;font:650 16.5px/1 Inter;letter-spacing:-.01em;color:{'var(--danger)' if hot else 'var(--ink)'}">{t}</div>
          <div style="margin-top:9px;font:400 12.6px/1.42 Inter;color:var(--ink3)">{d}</div></div>'''
    left = '''
      <div style="position:absolute;left:58px;top:70px;font:700 13px/1 Inter;letter-spacing:.15em;text-transform:uppercase;color:var(--acc2)">Track 02 · AI-driven scam pattern recognition</div>
      <div style="position:absolute;left:53px;top:98px;font-family:'Inter Display','Inter';font-weight:800;font-size:110px;line-height:1;letter-spacing:-.045em;color:var(--ink)">Rudra</div>
      <div style="position:absolute;left:58px;top:216px;width:600px;font:650 23px/1.25 Inter;letter-spacing:-.02em;color:var(--ink2)">Spots a scam in progress the moment Pay is tapped — before the PIN.</div>
      <div style="position:absolute;left:58px;top:284px;width:640px;font:400 14px/1.5 Inter;color:var(--body)">An SDK inside the bank’s own UPI app. It reads live-call, screen and payee clues, then:</div>
      ''' + oc + '''
      <div class="cap" style="position:absolute;left:58px;top:547px;font-size:10.5px;color:var(--acc2)">Team Havoc</div>
      <div style="position:absolute;left:170px;top:543px;font:500 14px Inter;color:var(--ink3)">Anshul · Saksham Mittal · Mayank Panchal · Dhruv Chauhan</div>'''
    phone = '''
      <div style="position:absolute;left:792px;top:84px;width:268px;height:442px;border:1.5px solid var(--rule2);border-radius:30px;background:#E9E4D8;padding:18px 16px">
        <div style="width:54px;height:5px;border-radius:3px;background:var(--hair);margin:0 auto 14px"></div>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="mono" style="font-size:9px;color:var(--muted);letter-spacing:.04em">BANK UPI APP</span>
          <span style="font:600 10px Inter;color:var(--danger)">● On a call · 04:12</span></div>
        <div style="margin-top:16px;font:400 10.5px Inter;color:var(--muted)">Paying</div>
        <div style="margin-top:3px;font:650 15px Inter;color:var(--ink)">Power Bill Desk</div>
        <div class="mono" style="margin-top:4px;font-size:9px;color:var(--muted)">New payee · account opened today</div>
        <div style="margin-top:9px;font:750 27px/1 Inter;letter-spacing:-.02em;color:var(--ink)">₹46,000</div>
        <div style="margin-top:16px;border:1.5px solid var(--danger);border-radius:10px;background:#E2DCCE;padding:13px 12px">
          <div style="font:650 14px/1.2 Inter;color:var(--danger)">Paused for 15 minutes</div>
          <div class="deva" style="margin-top:3px;font-size:11.5px;line-height:1.4;color:var(--acc2)">भुगतान 15 मिनट के लिए रोका गया है।</div>
          <div style="margin-top:8px;font:400 11px/1.45 Inter;color:var(--body)">Your screen is being shared right now.<br>This account was created in the last&nbsp;24&nbsp;hours.</div>
          <div style="margin-top:11px;height:30px;border:1px solid var(--rule);border-radius:7px;background:var(--fillB);display:flex;align-items:center;justify-content:center;font:600 11.5px Inter;color:var(--ink3)">Ask my trusted contact</div>
          <div style="margin-top:6px;height:30px;border:1px solid var(--rule);border-radius:7px;background:var(--fillB);display:flex;align-items:center;justify-content:center;font:600 11.5px Inter;color:var(--ink3)">Call my bank</div>
        </div>
      </div>'''
    body = chrome(N, 0, "") + left + phone + foot(
        '<span style="color:var(--ink3)"><b>₹22,495 crore</b> lost to cyber fraud in India in 2025 (MHA). In most of it nothing was hacked — '
        '<span class="a">the victim typed the PIN in themselves.</span></span>', stamp="TEAM HAVOC")
    return page(body)


def s02():
    cols = [
        ("18–28", "Youth", "Fake refunds",
         "A QR code to “return” money sent by mistake. Small amounts, paid in a hurry, often mid-chat.", "var(--ink)"),
        ("30–55", "Parents", "A family emergency",
         "A cloned voice of a child in trouble, or a fake traffic fine. Family panic beats any warning label.", "var(--ink)"),
        ("55+", "Seniors", "Digital arrest",
         "Hours on a call with a fake officer, screen shared, savings moved. Digital arrest alone took 9% of 2025’s losses (MHA).", "var(--danger)"),
    ]
    html = ""
    for i, (big, who, scam, d, col) in enumerate(cols):
        x = 58 + i * 348
        html += f'''<div style="position:absolute;left:{x}px;top:288px;width:316px">
          <div class="mono" style="font-weight:600;font-size:50px;line-height:1;letter-spacing:-.02em;color:{col}">{big}</div>
          <div style="margin-top:16px;font:650 15px/1 Inter;color:var(--ink2)">{who} · <span style="color:{col if i == 2 else 'var(--acc2)'}">{scam}</span></div>
          <div style="margin-top:9px;font:400 12.2px/1.5 Inter;color:var(--body)">{d}</div></div>'''
    body = chrome(N, 1, "02 · Who it happens to") + '<h1>Three ages. Three scams.<br>One shape.</h1>' + html + foot(
        'Different stories every time. The same things underneath: '
        '<b>a live call, panic, a brand-new payee, a rushed payment.</b>')
    return page(body)


def s03():
    stops = [("00:00", "Call starts", False), ("00:30", "Fake proof", False), ("01:15", "Panic", False),
             ("01:50", "Rushed payment", True), ("02:00", "Money gone", False)]
    html = ""
    for i, (t, n, on) in enumerate(stops):
        x = 58 + i * 216
        col = "var(--acc2)" if on else "var(--ink3)"
        html += f'''<div style="position:absolute;left:{x}px;top:242px;width:176px">
          <div class="mono" style="font-weight:600;font-size:14px;letter-spacing:.04em;color:{'var(--acc2)' if on else 'var(--body)'}">{t}</div>
          <div style="margin-top:10px;font:650 20px/1.1 Inter;letter-spacing:-.015em;color:{col}">{n}</div></div>'''
        if i < 4:
            html += f'<div style="position:absolute;left:{x + 181}px;top:266px;font:400 20px Inter;color:var(--muted)">→</div>'
    html += '''
      <div class="cap capd" style="position:absolute;left:58px;top:378px;font-size:12.5px">A normal bank</div>
      <div style="position:absolute;left:240px;top:372px;font:400 16.5px Inter;color:var(--ink3)">Checks one thing: is the PIN right? It is, and the money leaves.</div>
      <div style="position:absolute;left:58px;right:58px;top:412px;height:1px;background:var(--rule)"></div>
      <div class="cap capa" style="position:absolute;left:58px;top:438px;font-size:12.5px;color:var(--acc2)">Rudra</div>
      <div style="position:absolute;left:240px;top:432px;font:400 16.5px Inter;color:var(--ink2)">Looks the moment <b style="font-weight:650">Pay</b> is tapped: a live call, a screen being shared, a payee born yesterday.</div>
      <div style="position:absolute;left:240px;top:464px;font:400 12.5px Inter;color:var(--body)">Illustrative timeline of a typical coercion call.</div>'''
    body = chrome(N, 2, "03 · The threat") + '<h1>Two minutes, from hello<br>to drained.</h1>' + html + foot(
        'The scam is finished before the bank is allowed to look. <span class="a">So we look earlier.</span>')
    return page(body)


def s04():
    cols = [
        ("On the phone", "15", "Remote-access app running.", "So is real tech support."),
        ("The payment", "13", "Far bigger than her usual.", "So is a hospital bill."),
        ("The payee", "11", "Account opened yesterday.", "So was the new landlord’s."),
    ]
    html = ""
    for i, (cap, pts, a, b) in enumerate(cols):
        x = 58 + i * 348
        html += f'''<div style="position:absolute;left:{x}px;top:258px;width:320px">
          <div class="cap" style="font-size:12px;color:var(--acc2)">{cap}</div>
          <div style="margin-top:12px;display:flex;align-items:baseline;gap:8px">
            <span class="mono" style="font-weight:600;font-size:48px;line-height:1;color:var(--ink)">+{pts}</span>
            <span class="mono" style="font-size:17px;color:var(--body)">pts</span></div>
          <div style="margin-top:13px;font:400 15px/1.45 Inter;color:var(--ink3)">{a}<br><span style="color:var(--muted)">{b}</span></div></div>'''
    # scale bar: 0..100 across 1004px
    W = 1004
    html += f'''
      <div style="position:absolute;left:58px;top:430px;width:{W}px;height:9px;border-radius:5px;background:#D6CFBF"></div>
      <div style="position:absolute;left:58px;top:430px;width:{W * .20:.0f}px;height:9px;border-radius:5px;background:var(--faint)"></div>
      <div style="position:absolute;left:{58 + W * .40 - 1.5:.0f}px;top:424px;width:3px;height:21px;background:var(--acc2)"></div>
      <div style="position:absolute;left:{58 + W * .75 - 1.5:.0f}px;top:424px;width:3px;height:21px;background:var(--danger)"></div>
      <div class="mono" style="position:absolute;left:58px;top:455px;font-size:12px;color:var(--muted)">0</div>
      <div class="mono" style="position:absolute;left:{58 + W * .20 - 150:.0f}px;width:300px;text-align:center;top:455px;font-size:12px;color:var(--body)">one clue alone: 20 at most</div>
      <div class="mono" style="position:absolute;left:{58 + W * .40 - 100:.0f}px;width:200px;text-align:center;top:455px;font-size:12px;color:var(--acc2);font-weight:600">we ask at 40</div>
      <div class="mono" style="position:absolute;left:{58 + W * .75 - 140:.0f}px;width:280px;text-align:center;top:455px;font-size:12px;color:var(--danger);font-weight:600">a hold needs 75 + Lock Two</div>
      <div class="mono" style="position:absolute;right:58px;top:455px;font-size:12px;color:var(--muted)">100</div>'''
    body = chrome(N, 3, "04 · The clues") + '<h1>Every clue, alone,<br>accuses someone<br>innocent.</h1>' + html + foot(
        'Act on any one of these and you interrupt honest people all day. <b>That is why Rudra never acts on one signal.</b>')
    return page(body)


def s05():
    W = 1004
    segs = [(0, .40, "var(--safe)"), (.40, .75, "var(--acc)"), (.75, 1, "var(--danger)")]
    html = ""
    for a, b, c in segs:
        html += f'<div style="position:absolute;left:{58 + W * a + (2 if a else 0):.0f}px;top:255px;width:{W * (b - a) - (2 if a else 0):.0f}px;height:7px;border-radius:4px;background:{c}"></div>'
    labels = [
        (0, "Under 40 — silent", "Target: 98% of payments. Nobody is interrupted."),
        (.40, "40 to 74 — one question", "A 10-second card, then one tap."),
        (.75, "75+ and controlled", "15-minute hold. Her chosen contact and the bank can clear it early."),
    ]
    for a, t, s in labels:
        w = 330 if a < .75 else 250
        html += f'''<div style="position:absolute;left:{58 + W * a:.0f}px;top:276px;width:{w}px">
          <div style="font:650 14.5px/1 Inter;color:var(--ink)">{t}</div>
          <div style="margin-top:7px;font:400 11.6px/1.4 Inter;color:var(--body)">{s}</div></div>'''
    html += '''
      <div class="box" style="position:absolute;left:58px;top:370px;width:487px;height:100px;padding:18px 24px">
        <div class="cap capa">Lock one</div>
        <div style="margin-top:11px;font:400 14px/1.45 Inter;color:var(--ink3)">Call clues count <b style="font-weight:650;color:var(--ink)">only while a call is live</b>. No call, no points — not fewer points, none.</div></div>
      <div class="box" style="position:absolute;left:575px;top:370px;width:487px;height:100px;padding:18px 24px">
        <div class="cap capa">Lock two</div>
        <div style="margin-top:11px;font:400 14px/1.45 Inter;color:var(--ink3)">Holding money needs a live call <b style="font-weight:650;color:var(--ink)">and</b> screen control <b style="font-weight:650;color:var(--ink)">and</b> an abnormal payment. Miss one and it only asks.</div></div>'''
    html += '<div style="position:absolute;left:58px;top:486px;width:1004px;font:400 12.8px/1.45 Inter;color:var(--ink3)"><b style="font-weight:650;color:var(--acc2)">Extension (Track 01):</b> a voice-clone score from the phone maker plugs in as one more call clue. Lock One already gates it, and no decision depends on it.</div>'
    body = chrome(N, 4, "05 · The score") + '<h1>Added like a credit score.<br>Two locks on the alarm.</h1>' + html + foot(
        'Tested: a payment scoring <b>78</b> with no live call is only asked about. '
        '<span class="a">A high score alone never stops anyone’s money.</span>')
    return page(body)


def s06():
    cols = [
        ("0", "var(--safe)", "Rent to her landlord", "Paid monthly for 14 months. Silent."),
        ("48", "var(--acc)", "Fake refund QR", "One question: “Scanning a QR always <b>sends</b> money. Did you mean to send ₹9,999?”"),
        ("81", "var(--danger)", "Electricity cutoff", "On no scam list. Held 15 minutes; her chosen contact and the bank can clear it early."),
    ]
    html = ""
    for i, (n, c, t, d) in enumerate(cols):
        x = 58 + i * 346
        html += f'''<div style="position:absolute;left:{x}px;top:272px;width:316px">
          <div class="mono" style="font-weight:600;font-size:56px;line-height:1;letter-spacing:-.02em;color:{c}">{n}</div>
          <div style="margin-top:16px;font:650 15px/1 Inter;color:{c if i == 2 else 'var(--ink)'}">{t}</div>
          <div style="margin-top:9px;font:400 12.2px/1.45 Inter;color:var(--body)">{d}</div></div>'''
    pills = ["P95 under 150 ms", "False holds under 0.1%", "Known scams over 94%", "Unseen scams over 72%",
             "New scam shared in under 4 h"]
    html += '<div style="position:absolute;left:58px;top:428px;display:flex;align-items:center;gap:9px">'
    html += '<span class="cap capa" style="margin-right:6px;font-size:11.5px;color:var(--acc2)">Targets</span>'
    html += "".join(f'<span class="pill" style="font-size:11px;padding:7px 10px;color:var(--ink2);border-color:var(--rule2);background:var(--card)">{p}</span>' for p in pills) + "</div>"
    html += '<div style="position:absolute;left:58px;top:468px;width:1004px;font:400 12.4px/1.45 Inter;color:var(--body)">Scores from our engine (v0.4) on synthetic cases, with declared starting weights. Detection targets are measured at the finale on our synthetic test set; 4 h is a pilot target.</div>'
    body = chrome(N, 5, "06 · Does it work") + '<h1>No scam list knew it.<br>It scored 81 anyway.</h1>' + html + foot(
        'On the electricity scam every known-scam check came back negative. <b>It caught the shape, not the story.</b>')
    return page(body)


def s07():
    html = '''
      <div class="box" style="position:absolute;left:58px;top:236px;width:1004px;padding:22px 30px;background:var(--card);border-color:var(--rule)">
        <div style="display:flex;justify-content:space-between;align-items:flex-start">
          <div>
            <div style="font:650 19px/1 Inter;color:var(--ink);letter-spacing:-.01em">₹25,000 → emergency_clinic@upi</div>
            <div class="mono" style="margin-top:8px;font-size:11.5px;color:var(--ink3)">Name at the bank: <span style="color:var(--ink);font-weight:700">RAHUL KUMAR</span></div>
          </div>
          <div style="display:flex;gap:8px"><span class="pill">Call active</span><span class="pill">First-time payee</span></div>
        </div>
        <div style="margin-top:18px;font:650 16px/1.35 Inter;color:var(--ink)">This is much more than you usually send. Did you mean to send ₹25,000?</div>
        <div class="deva" style="margin-top:4px;font-size:15px;line-height:1.5;color:var(--acc2)">यह आपके सामान्य भुगतान से काफ़ी ज़्यादा है। क्या आप ₹25,000 भेजना चाहते थे?</div>
        <div style="margin-top:2px;font:400 12.6px/1.4 Inter;color:var(--body)">Callers can fake a family member’s voice. If unsure, hang up and call them back on their saved number.</div>
        <div style="margin-top:16px;display:flex;gap:18px">
          <div style="flex:1;height:38px;border:1.5px solid var(--danger);border-radius:8px;display:flex;align-items:center;justify-content:center;font:650 13.5px Inter;color:var(--danger)">Cancel payment</div>
          <div style="flex:1;height:38px;border:1px solid var(--rule);border-radius:8px;background:var(--fillB);display:flex;align-items:center;justify-content:center;font:600 13.5px Inter;color:var(--body)">Continue after 10 s — I know this payee</div>
        </div>
      </div>
      <div style="position:absolute;left:58px;top:482px;width:1004px;font:400 12.8px/1.45 Inter;color:var(--ink3)">“Report this payee?” is offered after Cancel, as its own step. Nothing is reported automatically. The question is what our engine asks for this case (score 44).</div>'''
    body = chrome(N, 6, "07 · What she sees") + '<h1>One card. Ten seconds.<br>One question.</h1>' + html + foot(
        'Spoken aloud in her own language. One alert per reason per day, maximum. <b>Interrupting her is a cost we budget for.</b>')
    return page(body)


def s08():
    cols = [
        ("Calls: yes / no", "The app reads whether a call is on. Never the number, never the audio."),
        ("Under 30 s", "A held payment is released early by the contact she chose in advance, plus the bank."),
        ("250 ms", "If our server lags, the bank half steps aside. The phone half still runs and can still ask."),
        ("On record", "Every decision logged with its reason, kept one year in India for an RBI or Ombudsman query."),
    ]
    html = ""
    for i, (t, d) in enumerate(cols):
        x = 58 + i * 261
        html += f'''<div style="position:absolute;left:{x}px;top:310px;width:236px">
          <div style="font:650 17px/1 Inter;letter-spacing:-.015em;color:var(--ink)">{t}</div>
          <div style="margin-top:11px;font:400 12.2px/1.5 Inter;color:var(--body)">{d}</div></div>'''
    never = ["Call audio", "Caller’s number", "Contacts", "Messages", "The UPI PIN", "Full account numbers"]
    chips = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 14px;border:1px solid var(--rule2);'
        f'border-radius:17px;background:var(--card);font:500 13px Inter;color:var(--ink3)">'
        f'<span style="font:700 13px Inter;color:var(--danger)">✕</span>'
        f'<span style="text-decoration:line-through;text-decoration-color:rgba(156,74,60,.55);text-decoration-thickness:1.5px">{n}</span></span>'
        for n in never)
    html += f'''<div class="cap capd" style="position:absolute;left:58px;top:430px;font-size:11.5px">Never collected — not even once</div>
      <div style="position:absolute;left:58px;top:454px;width:1004px;display:flex;flex-wrap:wrap;gap:10px">{chips}</div>'''
    body = chrome(N, 7, "08 · When we are wrong") + '<h1>It can be wrong. It cannot<br>be wrong quietly.</h1>' + html + foot(
        'Built for the DPDP Act 2023 and DPDP Rules 2025. <b>Rudra is never the reason an honest payment fails.</b>')
    return page(body)


def s09():
    flow = ["Tap Pay", "Rudra", "PIN<br>screen", "NPCI<br>rails", "Money<br>moves"]
    fl = ""
    for i, f in enumerate(flow):
        x = 552 + i * 106
        c = "var(--acc2)" if f == "Rudra" else "var(--ink3)"
        fl += f'<div style="position:absolute;left:{x}px;top:226px;font:650 16.5px/1.12 Inter;letter-spacing:-.01em;color:{c}">{f}</div>'
        if i < 4:
            fl += f'<div style="position:absolute;left:{x + 80}px;top:230px;font:400 18px Inter;color:var(--muted)">→</div>'
    phases = [
        ("Phase 1 · 30 days", "Prove it silently",
         "One partner bank. Every payment scored in the background, nobody sees a thing. Then match silent scores against the bank’s confirmed fraud cases."),
        ("Phase 2 · High risk first", "Seniors first",
         "A trusted contact she picks in advance is the confirm step. Then parents, then youth. Each bank tunes its own thresholds."),
        ("Phase 3 · Network", "One bank’s new scam",
         "An officer-confirmed shape reaches partner banks in under four hours via RBI’s DPIP. Patterns travel, never customer data. Mule accounts go to I4C."),
    ]
    ph = ""
    for i, (c, t, d) in enumerate(phases):
        x = 58 + i * 341
        ph += f'''<div class="box" style="position:absolute;left:{x}px;top:378px;width:322px;height:137px;padding:16px 19px;background:var(--card)">
          <div class="cap capa">{c}</div>
          <div style="margin-top:9px;font:650 14.5px/1 Inter;color:var(--ink)">{t}</div>
          <div style="margin-top:8px;font:400 11.4px/1.48 Inter;color:var(--body)">{d}</div></div>'''
    html = f'''
      <div class="cap capd" style="position:absolute;left:58px;top:212px;font-size:11.5px">Why not an app</div>
      <div style="position:absolute;left:58px;top:236px;width:440px;font:400 13.4px/1.55 Inter;color:var(--ink2)">An app that asks to watch your calls, your screen and your payments looks exactly like the scam it is trying to stop. Bank and UPI apps already have her trust and their device checks — so Rudra ships inside the one already on the phone.</div>
      <div class="cap" style="position:absolute;left:552px;top:198px;font-size:11.5px;color:var(--ink3)">Where it sits</div>
      {fl}
      <div style="position:absolute;left:552px;top:278px;width:510px;font:400 12.6px/1.5 Inter;color:var(--ink3)">Finishes before the PIN screen opens · zero changes to NPCI core rails.<br>Run by the bank’s fraud team.<br>Android’s own call warning knows the call, not the payment. Rudra knows both.</div>
      {ph}'''
    body = chrome(N, 8, "09 · Getting it to people") + '<h1 style="top:84px">Nobody downloads Rudra. Their<br>bank switches it on.</h1>' + html + foot(
        'Today each bank meets a new scam script on its own. <span class="a">We want the second bank to know within four hours.</span>')
    return page(body)


def s10():
    steps = [
        ("H0", "Lock contract", "One shared score format, frozen in hour one", False),
        ("0–12", "Scoring engine", "Points, both locks, one number out of 100", False),
        ("12–24", "Checkout + card", "Live toggles, bilingual card, 10 s timer", False),
        ("24–36", "Unseen scam view", "New scams grouped for an officer (Isolation Forest)", False),
        ("36–42", "Break it", "Hunt our own false alarms before judges do", True),
        ("42–48", "Freeze", "Code locked at 42h. Six hours of rehearsal", False),
    ]
    html = ""
    for i, (h, t, d, on) in enumerate(steps):
        x = round(58 + i * 170.8)
        col = "var(--acc2)" if i % 2 else "var(--ink2)"
        html += f'''<div style="position:absolute;left:{x}px;top:204px;width:160px">
          <div class="mono" style="font-weight:600;font-size:12.5px;letter-spacing:.04em;color:{col}">{h}</div>
          <div style="margin-top:9px;font:650 16px/1.15 Inter;letter-spacing:-.015em;color:{col}">{t}</div>
          <div style="margin-top:9px;font:400 12.6px/1.45 Inter;color:var(--ink3)">{d}</div></div>'''
        if i < 5:
            html += f'<div style="position:absolute;left:{x + 116}px;top:198px;font:400 21px Inter;color:var(--muted)">→</div>'
    html += '''
      <div class="box" style="position:absolute;left:58px;top:384px;width:560px;height:146px;padding:17px 20px;background:var(--card)">
        <div class="cap">The demo — three clicks, two minutes</div>
        <div style="margin-top:10px;font:400 12.6px/1.6 Inter;color:var(--ink2)">Rent to landlord → <b class="mono" style="color:var(--safe)">0</b>, nothing happens · Fake refund QR → <b class="mono" style="color:var(--acc)">48</b>, one question in Hindi · Electricity cutoff → <b class="mono" style="color:var(--danger)">81</b>, held.<br>Then switch the call off on that same scam: <b style="font-weight:650;color:var(--ink)">81 drops to 60 and it only asks.</b></div></div>
      <div class="box" style="position:absolute;left:636px;top:384px;width:426px;height:146px;padding:17px 20px;background:var(--card)">
        <div class="cap">Assumptions we name — and test</div>
        <div style="margin-top:9px;font:400 11.6px/1.5 Inter;color:var(--body)">Payee age, fan-in and fraud flags reach the bank via NPCI / DPIP (mocked in the demo). Base rate near 1 in 1,100 payments. Weights stay declared priors until a bank shares confirmed outcomes. Android first: iOS shares call and screen-capture state, not other apps.</div></div>'''
    body = chrome(N, 9, "10 · The 48 hours") + '<h1 style="top:84px">48 hours. One laptop. A demo<br>you can click.</h1>' + html + foot(
        'Team of four: engine, data, interface, demo. Python, FastAPI, Streamlit, scikit-learn. <b>Offline, on synthetic data only.</b>')
    return page(body)


SLIDES = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10]
