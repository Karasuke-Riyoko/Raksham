"""Add an editable cover slide to the front of the black-and-blue deck (Rudra_Complete_13Slides_Editable.pptx)."""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SRC = "Rudra_Complete_13Slides_Editable.pptx"
OUT = "Rudra_Complete_14Slides_Editable.pptx"

NAVY, SLATE, BLUE, SKY = "0F172A", "1E293B", "2563EB", "38BDF8"
GREY, LIGHT, MUTED, PALE = "475569", "CBD5E1", "94A3B8", "F1F5F9"
RED, RED_SOFT, LINE = "B91C1C", "F87171", "334155"

prs = Presentation(SRC)
blank = next(l for l in prs.slide_layouts if l.name == "Blank")
s = prs.slides.add_slide(blank)


def rgb(h):
    return RGBColor.from_string(h)


def box(x, y, w, h, fill=None, line=None, line_w=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name=None, adj=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if adj is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = adj
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(line_w or 1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    if name:
        sh.name = name
    return sh


def text(x, y, w, h, runs, size=12, color=NAVY, bold=False, align=PP_ALIGN.LEFT, font="Segoe UI",
         name=None, anchor=MSO_ANCHOR.TOP, spacing=None, target=None):
    """runs: str or list of (text, overrides-dict). Lines split on \n become paragraphs."""
    if target is None:
        sh = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    else:
        sh = target
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Emu(0)
    tf.margin_top = tf.margin_bottom = Emu(0)
    tf.vertical_anchor = anchor
    if isinstance(runs, str):
        runs = [(runs, {})]
    p = tf.paragraphs[0]
    p.alignment = align
    first = True
    for t, o in runs:
        parts = t.split("\n")
        for i, part in enumerate(parts):
            if i > 0:
                p = tf.add_paragraph(); p.alignment = align
            if not part:
                continue
            r = p.add_run(); r.text = part
            f = r.font
            f.name = o.get("font", font); f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.color.rgb = rgb(o.get("color", color))
        first = False
    if spacing:
        for para in tf.paragraphs:
            para.line_spacing = spacing
    if name:
        sh.name = name
    return sh


# background, same as every other slide
bg = box(0, 0, 13.333, 7.5, fill="FFFFFF", shape=MSO_SHAPE.RECTANGLE, name="Background")

# ---------- left: name, promise, three outcomes, team ----------
text(0.55, 0.55, 8.2, 0.3, "RAKSHAM AI CYBERSECURITY HACKATHON  ·  ROUND 1  ·  TRACK 02: AI-DRIVEN SCAM PATTERN RECOGNITION",
     size=9.5, color=BLUE, bold=True, name="Event and track")
text(0.5, 0.95, 7.5, 1.3, "Rudra", size=80, color=NAVY, bold=True, name="Product name")
text(0.55, 2.35, 7.6, 0.9, "Spots a scam in progress the moment Pay is tapped — before the PIN.",
     size=22, color=SLATE, bold=True, name="Tagline", spacing=1.05)
text(0.55, 3.3, 7.6, 0.6,
     "An SDK inside the bank’s own UPI app. It reads live-call, screen and payee clues, then does one of three things:",
     size=12.5, color=GREY, name="What it is")

outcomes = [
    ("1 · Stays silent", "Most payments. Nothing shown.", NAVY),
    ("2 · Asks one question", "A 10-second card, then one tap.", NAVY),
    ("3 · Holds 15 minutes", "Only with a live call, screen control and an odd payment.", RED),
]
for i, (t, d, c) in enumerate(outcomes):
    x = 0.55 + i * 2.55
    box(x, 4.1, 2.4, 1.1, fill=PALE, name=f"Outcome {i + 1} card", adj=0.12)
    text(x + 0.15, 4.22, 2.1, 0.3, t, size=12, color=c, bold=True, name=f"Outcome {i + 1} title")
    text(x + 0.15, 4.55, 2.1, 0.6, d, size=10, color=GREY, name=f"Outcome {i + 1} text")

box(0.55, 5.55, 7.6, 0.015, fill="E2E8F0", shape=MSO_SHAPE.RECTANGLE, name="Divider")
text(0.55, 5.72, 1.4, 0.3, "TEAM HAVOC", size=10, color=BLUE, bold=True, name="Team label")
text(1.95, 5.68, 6.4, 0.35, "Anshul (lead)  ·  Saksham Mittal  ·  Mayank Panchal  ·  Dhruv Chauhan",
     size=13, color=NAVY, bold=True, name="Team names")
text(0.55, 6.35, 7.6, 0.35,
     [("₹22,495 Cr ", {"bold": True, "color": NAVY, "font": "Consolas", "size": 12}),
      ("lost to cyber fraud in India in 2025 (MHA). Mostly nothing was hacked — ", {}),
      ("the victim typed the PIN in themselves.", {"bold": True, "color": BLUE})],
     size=10.5, color=GREY, name="Hook stat")

# ---------- right: the phone, showing what demo C actually returns ----------
box(9.0, 0.7, 3.5, 5.75, fill=NAVY, name="Phone", adj=0.09)
box(10.43, 0.85, 0.64, 0.06, fill=LINE, name="Phone notch", adj=0.5)
text(9.3, 1.08, 1.6, 0.22, "BANK UPI APP", size=8, color=MUTED, bold=True, font="Consolas", name="App label")
text(10.6, 1.06, 1.6, 0.22, "● On a call · 04:12", size=8.5, color=RED_SOFT, bold=True, align=PP_ALIGN.RIGHT, name="Call status")
text(9.3, 1.45, 2.9, 0.22, "Paying", size=9, color=MUTED, name="Paying label")
text(9.3, 1.66, 2.9, 0.3, "Power Bill Desk", size=13.5, color="FFFFFF", bold=True, name="Payee")
text(9.3, 1.98, 2.9, 0.22, "New payee · account opened today", size=8, color=MUTED, font="Consolas", name="Payee facts")
text(9.3, 2.22, 2.9, 0.5, "₹46,000", size=26, color="FFFFFF", bold=True, name="Amount")

box(9.22, 2.95, 3.06, 2.85, fill=SLATE, line=RED_SOFT, line_w=1.5, name="Hold card", adj=0.07)
text(9.4, 3.08, 2.75, 0.3, "Paused for 15 minutes", size=12.5, color=RED_SOFT, bold=True, name="Hold title")
text(9.4, 3.4, 2.75, 0.28, "भुगतान 15 मिनट के लिए रोका गया है।", size=10, color=LIGHT, font="Nirmala UI", name="Hold title Hindi")
text(9.4, 3.72, 2.75, 0.62, "Your screen is being shared right now.\nThis account was created in the last 24 hours.",
     size=9, color=LIGHT, name="Hold reasons")
for j, label in enumerate(["Ask my trusted contact", "Call my bank"]):
    b = box(9.4, 4.48 + j * 0.56, 2.7, 0.42, fill=NAVY, line=LINE, line_w=1, name=f"Button {j + 1}", adj=0.2)
    text(0, 0, 0, 0, label, size=10, color="FFFFFF", bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, target=b)
text(9.0, 6.55, 3.5, 0.25, "What she sees in demo C · engine score 81", size=9, color="64748B",
     align=PP_ALIGN.CENTER, name="Phone caption")

# move the new slide to the front
ids = prs.slides._sldIdLst
new = list(ids)[-1]
ids.remove(new)
ids.insert(0, new)

# the old first slide no longer needs the track/team/solution strip: the cover carries it
old_first = prs.slides[1]
for sh in list(old_first.shapes):
    if sh.name == "Track, team and solution":
        sh._element.getparent().remove(sh._element)

# notes for the cover, like the rest of the deck
s.notes_slide.notes_text_frame.text = (
    "Cover. Rudra, Track 02, Team Havoc: Anshul (lead), Saksham Mittal, Mayank Panchal, Dhruv Chauhan. "
    "The phone shows the real engine output for demo C (score 80.9, Tier 2 hold, top two reasons).")

cp = prs.core_properties
cp.title = "Rudra — complete deck (editable)"
cp.author = cp.last_modified_by = "Team Havoc"
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
