"""Build the corrected cream Rudra deck: PNGs, two .pptx files, and one vector PDF for submission."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Emu
from pypdf import PdfWriter, PdfReader

import slides_pitch as sp
import slides_arch as sa

ROOT = Path(__file__).parent
OUT = ROOT / "out"
PNG = ROOT / "png"
HTML = ROOT / "html"
for d in (OUT, PNG, HTML):
    d.mkdir(exist_ok=True)

pages = [(f"pitch_{i + 1:02d}", f()) for i, f in enumerate(sp.SLIDES)]
pages += [(f"arch_{i + 1}", f()) for i, f in enumerate(sa.ARCH)]
pages += [("appendix", sa.appendix())]

texts, pdfs = {}, []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1120, "height": 630}, device_scale_factor=2)
    for name, html in pages:
        f = HTML / f"{name}.html"
        f.write_text(html, encoding="utf-8")
        pg.goto(f.as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(150)
        pg.screenshot(path=str(PNG / f"{name}.png"))
        texts[name] = pg.evaluate("document.querySelector('.slide').innerText")
        pdf = HTML / f"{name}.pdf"
        pg.pdf(path=str(pdf), width="1120px", height="630px", print_background=True,
               margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, page_ranges="1")
        pdfs.append(pdf)
        print("rendered", name)
    b.close()


def pack(names, out_name):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
    blank = prs.slide_layouts[6]
    for n in names:
        s = prs.slides.add_slide(blank)
        pic = s.shapes.add_picture(str(PNG / f"{n}.png"), 0, 0, prs.slide_width, prs.slide_height)
        pic.name = n
        # slide copy in the notes, so the text stays reusable even though the slide is an image
        s.notes_slide.notes_text_frame.text = texts[n]
    cp = prs.core_properties
    cp.author, cp.last_modified_by, cp.comments = "Team Havoc", "Team Havoc", ""
    cp.title = "Rudra — " + out_name.replace(".pptx", "").replace("_", " ")
    prs.save(str(OUT / out_name))
    print("saved", out_name)


pack([n for n, _ in pages if n.startswith("pitch")], "Rudra_Pitch_Deck_10Slides.pptx")
pack([n for n, _ in pages if n.startswith("arch")], "Rudra_Architecture_3Pages.pptx")
pack(["appendix"], "Rudra_Appendix_Disclosures.pptx")
# the whole submission as one PowerPoint (same 14 pages as the PDF)
pack([n for n, _ in pages], "Rudra_Round1_Submission_DRAFT.pptx")

w = PdfWriter()
for pdf in pdfs:
    r = PdfReader(str(pdf))
    w.add_page(r.pages[0])
w.add_metadata({"/Title": "Rudra — Team Havoc — Round 1 submission", "/Author": "Team Havoc"})
with open(OUT / "Rudra_Round1_Submission_DRAFT.pdf", "wb") as fh:
    w.write(fh)
print("saved Rudra_Round1_Submission_DRAFT.pdf", len(pdfs), "pages")
