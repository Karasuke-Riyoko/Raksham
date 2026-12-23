"""Apply the audit fixes to the native-shape 13-slide deck, keeping every shape and run format.

Each edit: (slide_no, text_prefix, parts). parts is a str (one run, formatted like run 0)
or a list of (text, source_run_index) — each new run copies the formatting of that source run.
"""
import copy
import sys
from pptx import Presentation

SRC = sys.argv[1]
DST = sys.argv[2]

E = []
def e(slide, prefix, parts):
    E.append((slide, prefix, parts))

# ---------------- Slide 1 ----------------
e(1, "Signal: Voice Clone + Call", "Signal: Live Call + New Payee")
e(1, "Signal: 30m Call + Drain", "Signal: Live Call + Drain")
e(1, "Signal: Fake SMS + Rushed PIN", "Signal: New Payee + Saved QR")
e(1, "Signal: Risky Link / Overlay App", "Signal: Paid via Link / Remote App")
e(1, "Rushed PIN", "Rushed Entry")
e(1, "₹11,000+ Cr", "₹22,495 Cr")
e(1, "Lost to digital fraud in India (I4C / MHA)", "Lost to cyber fraud, 2025 (MHA)")
e(1, "7,000+ / Day", "7,700 / Day")
e(1, "Cyber fraud complaints (85% hit UPI)", "Fraud complaints, 2025 (MHA)")
e(1, "< 90 Secs", "9%")
e(1, "For scammers to cash out via mule accounts", "Of 2025 losses: digital arrest (MHA)")

# ---------------- Slide 2 ----------------
e(2, "50% of All Scams", "Youth: Fake Refunds")
e(2, "Happens to youth (many small losses daily)", "QR codes to 'return' money sent by mistake")
e(2, "3x Jump in Fake Calls", "Parents: Family Panic")
e(2, "Parents targeted by fake voices & challan links", "Cloned voices of a child & fake challan links")
e(2, "60% of Money Lost", "Seniors: Digital Arrest")
e(2, "Seniors lose the biggest amounts (life savings)", "9% of all 2025 cyber-fraud losses (MHA)")
e(2, "Scams Faced: \"Sent Money by Mistake\"", [("Scams Faced:", 0), (" \"Sent money by mistake\" refund QRs & fake cashback links.", 1)])
e(2, "Red Flag: Entering PIN in <2s", "Red Flag: Saved QR + new payee + rushed entry")
e(2, "Red Flag: Unknown call active", "Red Flag: Live call + paying a new clinic ID")
e(2, "Red Flag: 30m call + screen-share", "Red Flag: Live call + screen-share + 70% savings sent")

# ---------------- Slide 3 ----------------
e(3, "Normal banks only look at the", [("Normal banks only check the ", 0), ("final second", 1),
     (" (was the PIN right?). Rudra looks at ", 2), ("the moment Pay is tapped", 3), (" — what is happening on the phone right then.", 4)])
e(3, "4. Rushed PIN", "4. Rushed Payment")
e(3, "Flags unknown caller + fake audio/ID", "Checks payee's bank name")
e(3, "🎭 AI Check", "🪪 Name")
e(3, "📲 Overlay", "📲 Screen")
e(3, "Rushes victim to enter PIN on collect request", "Rushes victim to pay a brand-new payee")
e(3, "30s pause + voice warning", "10s card + spoken alert")
e(3, "⚡ <2s PIN", "⚡ Rushed")
e(3, "⚡ REAL EXAMPLE: RAJESH (52)", "⚡ ILLUSTRATIVE CASE: AGE 52 — ₹45,000 \"BANK KYC\" SCAM CALL")
e(3, "Normal Bank: Loses ₹45k | Rudra: Saved", "Normal Bank: Loses ₹45k | Rudra: Held")
e(3, "🟡 Stage 3–4: 30s In-App Pause", "🟡 Stage 3–4: 10s Question Card")
e(3, "Pauses rushed PIN screen + speaks local warning", "Asks one question + speaks a local warning")
e(3, "High-risk transfer requires Trusted Contact + Bank check", "15-min hold; her chosen contact + bank can clear it")

# ---------------- Slide 4 ----------------
e(4, "HANDS (MAX CLUE)", "PAYING (MAX CLUE)")
e(4, "12 pts · Hurried User", "8 pts · Paying a Bill")
e(4, "MONEY (MAX CLUE)", "MONEY & PAYEE (MAX CLUE)")
e(4, "16 pts · New Shop / Rent", "13 pts · Hospital Bill")
e(4, "STRONGEST SINGLE CLUE", "ONE CLUE, AT MOST")
e(4, "26 out of 100", "20 out of 100")
e(4, "👆 What Hands Are Doing", "👆 How She Is Paying")
e(4, "Max 12 pts", "Max 8 pts")
e(4, "PIN in 4s (half usual speed)", "Amount typed 2× faster")
e(4, "Payment details pasted, not typed", "Payment details pasted, not typed")
e(4, "Pause-tap-pause coaching rhythm", "Paid from a link in a chat")
e(4, "Reading an invoice", "A shop's link")
e(4, "Switching from WhatsApp/SMS", "QR read from a saved picture")
e(4, "Paying a friend", "A QR sent by a shop")
e(4, "Max 16 pts", "Max 13 pts")
e(4, "Recipient account <1 day old", "Recipient account <1 day old")
e(4, "Amount is 10× user's normal", "Amount far above her normal")
e(4, "Uses 62% of account balance", "Uses over half the balance")
e(4, "Max 26 pts", "Max 15 pts")
e(4, "Artificial voice, no live call", "Opened the app mid-call")
e(4, "A bad headset", "A plumber's call")
e(4, "Artificial voice + call is live", "Screen shared on a live call")
e(4, "Still under 40 alone", "Still under 40 alone")
e(4, "Without a live call, a noisy Bluetooth headset counts for zero.", "Without a live call, call-linked clues count for zero.")

# ---------------- Slide 5 ----------------
e(5, ">98% of payments", "Target: 98%")
e(5, "One question + local voice alert. 1 tap to dismiss.", "One spoken question. 10s card, then 1 tap.")
e(5, "15-min pause + Trusted Family & Bank confirm.", "15-min hold. Her chosen contact + bank can clear it.")
e(5, "-15 to -30 pts", "-12 to -17 pts")
e(5, "• Saved Contact:", [("• ", 0), ("Standing Instruction:", 1), (" Autopay or scheduled payment", 2)])
e(5, "🔒 Lock 1: Voice + Live Call", "🔒 Lock 1: Live Call Only")
e(5, "Voice check only counts", [("Call-linked clues ", 0), ("only count while a call is live", 1), (".", 2)])
e(5, "With no call on the line", [("With no call on the line, they are worth ", 0), ("nothing", 1),
     (". An optional phone-maker voice score is gated the same way.", 2)])
e(5, "80/100 Still Passes", "78/100 Still Asks")
e(5, "Pausing money needs", [("Holding money needs ", 0), ("live call + screen control + abnormal payment", 1), (" at once.", 2)])
e(5, "Tested:", [("Tested:", 0), (" 6× amount + 90% drain + paid from a link (", 1), ("no call", 2), (") scores ", 3),
     ("78", 4), (" ➔ still only asks a question!", 5)])
e(5, "🟡 Fake KYC \"refund\" request", "🟡 Fake refund QR (known scam type)")
e(5, "\"Did you mean to SEND ₹9,999?\"", "\"A QR always SENDS money. Send ₹9,999?\"")
e(5, "🔴 Electricity-cutoff scam (never seen before)", "🔴 Electricity-cutoff scam (on no scam list)")
e(5, "84", "81")
e(5, "15m pause + Family & Bank confirm", "15-min hold + chosen contact & bank")
e(5, "We never taught it", [("", 0), ("No scam list", 1), (" knew that electricity scam — it scored ", 2), ("81 / 100", 3),
     (" from the shape. Once an officer confirms it, partner banks learn it in ", 4), ("< 4 hours", 5), (".", 6), (" ", 7),
     ("Scammers never change — only their story does.", 8)])

# ---------------- Slide 6 ----------------
e(6, "We validate Rudra across", [("We validate Rudra on synthetic scam cases, age-group fairness, red-team scammer bypass tricks, and a risk-free ", 0),
     ("30-day Bank Shadow Mode", 1), (" matched against the bank's ", 2), ("confirmed fraud cases", 1), (".", 4)])
e(6, "On-Device / Total Speed", "Target: On-Device / Total")
e(6, "False Pause Rate", "Target: False Hold Rate")
e(6, "Known Scams Caught", "Target: Known Scams Caught")
e(6, "Unseen Scams Caught", "Target: Unseen Scams Caught")
e(6, "14d ➔ < 4h", "< 4h")
e(6, "New Outbreak Contained", "Target: New Scam Shared")
e(6, "• Payments & AI Media:", [("• Public Payment Data:", 0), (" PaySim & IEEE-CIS (money clues only, under Kaggle terms)", 1)])
e(6, "• Indian Scam Feeds:", [("• Synthetic Indian Scams:", 0), (" Scripted refund-QR, challan & cutoff sessions", 1)])
e(6, "• Age-Group Fairness:", [("• Age-Group Fairness:", 0), (" Youth fast ₹60 chai ≠ panic; senior slow typing ≠ coached hesitation", 1)])
e(6, "• Multi-App Overlay Attacks:", [("• Remote-Control Attacks:", 0), (" Detects screen-share & remote apps (AnyDesk) while the banking app is open", 1)])
e(6, "• \"Call on 2nd Phone\":", [("• \"Call on 2nd Phone\":", 0), (" Caught via paste + rushed typing on the amount screen", 1)])
e(6, "• Zero-Knowledge Catch:", [("• Zero-Knowledge Catch:", 0), (" Target >72% caught on first contact via shape", 1)])
e(6, "• 14 Days ➔ <4 Hours:", [("• Under 4 Hours:", 0), (" Groups repeating new shapes for an officer to confirm", 1)])
e(6, "• 30-Day Shadow Mode:", [("• 30-Day Shadow Mode:", 0), (" Silent scores matched vs. the bank's confirmed fraud cases", 1)])
e(6, "14-Day Delay", "Slow to Adapt")
e(6, "Misses active calls & takes ~2 weeks", "Misses active calls; each bank writes rules for new scams alone.")
e(6, "~12% False Alarms", "Alert Fatigue")
e(6, "Flags 1 in 8 honest users", "Acting on one clue interrupts honest people in a hurry all day.")
e(6, "<0.1% False Pause", "Target <0.1%")
e(6, "Catches >94% known", "Targets: >94% known & >72% unseen scams; new scams shared in <4h.")

# ---------------- Slide 7 ----------------
e(7, "🛡️ RUDRA SAFETY PAUSE", "🛡️ RUDRA SAFETY CHECK")
e(7, "📞 Unknown Call Active", "📞 Call Active")
e(7, "🔊 Voice Active", "🪪 RAHUL KUMAR")
e(7, "Wait:", [("Wait:", 0), (" You are on a call right now. Entering your PIN ", 1), ("always sends money out", 2),
     ("—it never receives a refund or cancels a fine.", 3)])
e(7, "रुकिए!", "रुकिए! आप अभी कॉल पर हैं। पिन डालने से पैसा हमेशा आपके खाते से कटता है, कभी आता नहीं है।")
e(7, "✖ Cancel & Report Scam ID (1-Tap)", "✖ Cancel Payment (then: report?)")
e(7, "• 5% Stability Band:", [("• 5-Point Stability Band:", 0), (" Prevents alerts from flickering near thresholds", 1)])
e(7, "• Visual Cause Pills:", [("• Visual Cause Pills:", 0), (" Shows exact triggers (", 1), ("\"Call Active + New Payee\"", 2), (")", 3)])
e(7, "• 10s Anti-Panic Pause:", [("• 10s Read Time:", 0), (" Card stays 10s while the warning is spoken", 1)])
e(7, "• Emergency Bypass:", [("• Emergency Bypass:", 0), (" Holds clear early via her chosen contact + bank", 1)])
e(7, "• 1-Tap 1930 Flag:", [("• Report Is a Separate Step:", 0), (" After Cancel she chooses; an officer reviews it", 1)])
e(7, "90% Click Ignore", "Easy to Ignore")

# ---------------- Slide 8 ----------------
e(8, "0 Bytes Stored", "Yes / No Only")
e(8, "Call audio never leaves phone", "Call state — never audio or number")
e(8, "< 30s Override", "< 30s Early Clear")
e(8, "Instant Family / Bank unlock", "Her chosen contact + bank")
e(8, "On-Device RAM", "On-Device Only")
e(8, "• No Call Recording:", [("• ", 0), ("No Call Audio:", 1),
     (" Apps can't hear calls, and Rudra never tries. A voice score is used only if a phone-maker partner supplies one.", 2)])
e(8, "• Yes/No OS Flags Only:", [("• ", 0), ("Yes/No OS Flags Only:", 1), (" Checks if a call/screen-share is active (", 2),
     ("CALL_STATE_OFFHOOK", 3), (")—never reads contacts, call log or chats.", 4)])
e(8, "• Real Hospital / Urgent Bypass:", [("• ", 0), ("Real Hospital / Urgent Bypass:", 1),
     (" Any held transfer clears early via the contact she chose in advance + a bank check.", 2)])
e(8, "• Explainable RBI Trail:", [("• ", 0), ("Explainable RBI Trail:", 1),
     (" Logs exact reason codes (never \"black-box AI\") for disputes & Ombudsman review, kept 180 days in India.", 2)])
e(8, "🇮🇳 DPDP Act 2023 Aligned", "🇮🇳 Built for DPDP Act & Rules")
e(8, "Zero personal data or audio harvesting", "No audio, contacts or chats")
e(8, "🏛️ RBI Ombudsman Ready", "🏛️ Ombudsman-Ready Logs")
e(8, "100% explainable reason-code logs", "Every decision has a reason")
e(8, "⚡ 99.999% UPI Availability", "⚡ Fail-Open by Design")
e(8, "Fail-open circuit breaker prevents deadlocks", "If Rudra fails, payments go")

# ---------------- Slide 9 ----------------
e(9, "A separate app asking", [("A separate app asking to watch your calls, screen, and payments looks ", 0),
     ("just like the scam it is trying to stop", 1), (". Google Play allows these checks only in banking apps, so ", 2),
     ("Rudra is built into the UPI app, banking app, or wallet", 3), (".", 4)])
e(9, "● PIN speed vs. user's normal", [("●", 0), (" Typing speed vs. her normal", 1)])
e(9, "● Voice checked in RAM", [("●", 0), (" Paid from a link or saved QR?", 1)])
e(9, "● Linked to a known scam cluster?", [("●", 0), (" DoT FRI / I4C registry flag?", 1)])
e(9, "Runs inside one partner bank", [("Runs inside one partner bank's app. Every payment is scored silently in the background — ", 0),
     ("nobody sees a pop-up", 1), (". After 30 days, we match our silent scores against the bank's ", 2), ("confirmed fraud cases", 3), (".", 4)])
e(9, "Seniors lose 60% of total money", [("Digital arrest took 9% of 2025 losses (MHA)", 0),
     (", so warnings roll out to seniors first, with a contact they pick in advance as the confirm step, then parents and youth.", 1)])
e(9, "A confirmed scam shape travels", [("Officer-confirmed shapes reach partner banks via RBI's DPIP in ", 0), ("under 4 hours", 1),
     (". Never customer data — just the pattern. Mule accounts go to ", 2), ("I4C's Suspect Registry", 3), (".", 4)])
e(9, "✔ Checkpoint: Today", [("✔ Checkpoint:", 0), (" Today each bank meets a new scam alone. Target: the next bank knows within ", 1),
     ("4 hours", 2), (".", 5)])

# ---------------- Slide 10 ----------------
e(10, "Held-out scam clusters itself for analysts", "New scams grouped for an officer (Isolation Forest)")
e(10, "Real scam research, Hindi/English copy", "Synthetic scam scenarios, Hindi/English copy, false-alarm testing, live demo")

# ---------------- Slide 11 (Arch 1) ----------------
e(11, "Call on (yes/no), screen-share (yes/no), PIN speed.", "Call on (yes/no), screen-share (yes/no), typing speed. Half a blink, works offline")
e(11, "Receiver account age, payments this hour, past reports.", "Receiver account age, payments this hour, FRI / I4C flags. Half a blink")
e(11, "Live call (yes/no) · Screen-share running (yes/no) · PIN typed", "Live call (yes/no) · Screen-share running (yes/no) · Amount typed much faster than usual.")
e(11, "How old is the receiving account ·", "How old is the receiving account · Payments made in the last hour · Flagged by DoT FRI or I4C.")

# ---------------- Slide 12 (Arch 2) ----------------
e(12, "Each clue is worth fixed points", "Each clue adds points across typing, payment, payee and call state")
e(12, "Take points off for a saved caller", "Take points off for autopay or a shop/landlord paid monthly")
e(12, "Voice check only counts if a call", "Call clues only count if a call is actually going on. No call, no points")
e(12, "Needs live call + phone control", "Needs live call + screen control + abnormal payment. Miss one → only asks a question")
e(12, "Call on (yes/no) · Screen shared · PIN speed", "Call on (yes/no) · Screen shared · Typing speed · Link or saved-QR start.")
e(12, "Score out of 100 · Plain reason · Receiver ID scrambled, kept 90 days", "Score out of 100 · Plain reason · Receiver ID scrambled, kept 180 days in India.")
e(12, "Call audio (never recorded)", "Call audio & caller's number · Messages, WhatsApp, SMS · Contacts · UPI PIN · Full account numbers.")

# ---------------- Slide 13 (Arch 3) ----------------
e(13, "Stays quiet, asks one question", [("Stays quiet, asks one question, or holds the payment for 15 minutes. ", 0),
     ("A hold is not a block", 1), (" — the money stays hers; her chosen contact + the bank can clear it early.", 2)])
e(13, "Once approved, other banks are warned", [("Once approved, partner banks are warned via RBI's DPIP and confirmed mule accounts go to ", 0),
     ("I4C's Suspect Registry", 1), (". Only the pattern travels — customer details never leave the bank.", 2)])
e(13, "Slow/down → steps aside.", "Slow/down → steps aside. Wrong question → 1 tap after 10s. Emergency → her chosen contact + bank clear it, logged.")

# ---------------- follow-up gaps (11 Oct, 20:05) ----------------
e(2, "Scammers change their trick", "Scammers change their trick by the victim's age, fear and bank balance, while bank rules treat every user the same. Personas below are illustrative.")
e(6, "• Weak-4G Fallback:", [("• Under-18 Accounts:", 0), (" Typing and habit clues are switched off (DPDP Act, s.9)", 1)])
e(9, "● How old is recipient's account?", [("●", 0), (" Payee account age (via NPCI / DPIP)?", 1)])
e(9, "Runs automatically with the app during checkout", [("Android's own call warning knows the call, not the payment — ", 0), ("Rudra knows both", 1), (".", 2)])

# ---------------- audit batch 2 (11 Oct, 21:30): brief + rules + logic ----------------
e(1, "Fraud complaints, 2025 (MHA)", "Cybercrime reports, 2025 (MHA)")
e(7, "Wait:", [("Ask:", 0), (" This is much more than you usually send. Did you mean to send ₹25,000? ", 1),
     ("Your PIN always sends money out", 2), (".", 3)])
e(7, "रुकिए!", "यह आपके सामान्य भुगतान से काफ़ी ज़्यादा है। क्या आप ₹25,000 भेजना चाहते थे? पिन डालने से पैसा हमेशा कटता है।")
e(8, "• Explainable RBI Trail:", [("• ", 0), ("Explainable RBI Trail:", 1),
     (" Logs exact reason codes (never \"black-box AI\") for disputes & Ombudsman review, kept one year in India.", 2)])
e(8, "• 250ms Circuit-Breaker:", [("• ", 0), ("250ms Circuit-Breaker:", 1), (" If the cloud lags or drops, the bank half steps aside in ", 2),
     ("250ms", 3), ("; the phone half still runs and can still ask.", 4)])
e(9, "A separate app asking", [("A separate app asking to watch your calls, screen, and payments looks ", 0),
     ("just like the scam it is trying to stop", 1), (". Bank and UPI apps already have the user's trust and device checks, so ", 2),
     ("Rudra is built into the UPI app, banking app, or wallet", 3), (".", 4)])
e(9, "🏦 At the Bank Server (Pre-PIN API Check)", "🏦 At the Bank (run by its fraud team)")
e(6, "• \"Call on 2nd Phone\":", [("• Hang-Up or 2nd Phone:", 0), (" Still asked: new payee, drain and rushed typing still score", 1)])
e(10, "👥 TEAM OF 4 — ROLE OWNERSHIP", "👥 TEAM HAVOC — ROLE OWNERSHIP")
e(10, "🔀 Two build tracks", [("📌 ", 0), ("Assumptions:", 1),
     (" payee data via NPCI/DPIP (mocked) · base rate ~1 in 1,100 · weights declared", 2)])
e(11, "Phone never listens to the call", "Opt-in · never hears the call · bank asks the customer nothing new")
e(12, "Score out of 100 · Plain reason · Receiver ID scrambled, kept 180 days", "Score out of 100 · Plain reason · Receiver ID scrambled, kept one year in India.")
e(12, "Call on (yes/no) · Screen shared · Typing speed", "Opt-in: call on (yes/no) · screen shared · typing speed · link or saved-QR start.")
e(13, "Slow/down → steps aside.", "Slow/down → phone half still asks. Wrong question → 1 tap after 10s. Missed scam → 1930 report becomes a new shape. Emergency → chosen contact + bank.")


def set_runs(shape, parts):
    tf = shape.text_frame
    para = tf.paragraphs[0]
    old = [r._r for r in para.runs]
    if isinstance(parts, str):
        parts = [(parts, 0)]
    new = []
    for text, idx in parts:
        el = copy.deepcopy(old[min(idx, len(old) - 1)])
        el.find("{http://schemas.openxmlformats.org/drawingml/2006/main}t").text = text
        new.append(el)
    anchor = old[0]
    for el in new:
        anchor.addprevious(el)
    for el in old:
        para._p.remove(el)
    # drop any extra paragraphs (none expected)
    for extra in tf.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)


prs = Presentation(SRC)
done, problems = 0, []
for slide_no, prefix, parts in E:
    s = prs.slides[slide_no - 1]
    hits = [sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip().startswith(prefix)]
    if len(hits) != 1:
        problems.append((slide_no, prefix, len(hits)))
        continue
    old_len = len(hits[0].text_frame.text)
    set_runs(hits[0], parts)
    new_len = len(hits[0].text_frame.text)
    if new_len > old_len * 1.15 and new_len - old_len > 8:
        print(f"  longer  s{slide_no}: {old_len}->{new_len}  {prefix[:40]}")
    done += 1

# slide 4: point values sit in their own shapes, matched by row
NEWPTS = {"Amount typed 2× faster": "7", "Payment details pasted, not typed": "5", "Paid from a link in a chat": "8",
          "QR read from a saved picture": "8", "Recipient account <1 day old": "11", "Amount far above her normal": "13",
          "Uses over half the balance": "8", "First time paying this person": "7", "Remote-access app running": "15",
          "Screen being shared": "13", "On a phone call while paying": "6", "Opened the app mid-call": "6",
          "Screen shared on a live call": "9"}
s4 = [sh for sh in prs.slides[3].shapes if sh.has_text_frame and sh.text_frame.text.strip()]
for label, val in NEWPTS.items():
    L = [sh for sh in s4 if sh.text_frame.text.strip() == label]
    assert len(L) == 1, label
    cy = L[0].top + L[0].height / 2
    c = [sh for sh in s4 if sh.text_frame.text.strip().isdigit() and 0 < sh.left - L[0].left < 3000000
         and abs(sh.top + sh.height / 2 - cy) < 200000]
    assert len(c) == 1, label
    c[0].text_frame.paragraphs[0].runs[0].text = val

# slide 1: track, team and one-sentence solution (brief: first pitch-deck item)
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
s1 = prs.slides[0]
tb = s1.shapes.add_textbox(Emu(195937), Emu(1060000), Emu(11865131), Emu(520000))
tf = tb.text_frame
tf.word_wrap = True
p1 = tf.paragraphs[0]
r1 = p1.add_run()
r1.text = "TRACK 02 · AI-DRIVEN SCAM PATTERN RECOGNITION  ·  TEAM HAVOC — Anshul (lead), Saksham Mittal, Mayank Panchal, Dhruv Chauhan"
r1.font.name, r1.font.size, r1.font.bold = "Segoe UI", Pt(10), True
r1.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
p2 = tf.add_paragraph()
r2 = p2.add_run()
r2.text = "Rudra sits inside the bank's own app: the moment Pay is tapped, it reads live-call, screen and payee clues, then stays silent, asks one question, or holds the payment before the PIN screen."
r2.font.name, r2.font.size, r2.font.bold = "Segoe UI", Pt(10), False
r2.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
tb.name = "Track, team and solution"

prs.core_properties.title = "Rudra — Team Havoc — Round 1 (editable)"
prs.core_properties.author = "Team Havoc"
prs.core_properties.last_modified_by = "Team Havoc"
prs.core_properties.comments = ""
prs.save(DST)
print(f"applied {done}/{len(E)} edits")
for p in problems:
    print("  PROBLEM", p)
