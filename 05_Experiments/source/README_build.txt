How to rebuild the cream Rudra slides
=====================================

The slides are HTML pages rendered to 2240x1260 PNGs and a vector PDF.
Edit the wording in slides_pitch.py (10 pitch slides) or slides_arch.py
(3 architecture pages + appendix), then rebuild.

One-time setup (in this folder):
  pip install playwright python-pptx pypdf
  python -m playwright install chromium
  npm install @fontsource/jetbrains-mono@5.2.5 @fontsource/noto-sans-devanagari@5.2.6
  Install the Inter and Inter Display fonts on the machine (rsms.me/inter).

Build:
  python build_all.py
  -> out/Rudra_Pitch_Deck_10Slides.pptx
     out/Rudra_Architecture_3Pages.pptx
     out/Rudra_Appendix_Disclosures.pptx
     out/Rudra_Round1_Submission_DRAFT.pdf

Colours live in base.py (PALETTES). Add the dark or white palette there
to re-skin every page at once.

fix_editable.py is the script that applied the fixes to the native-shape
13-slide deck:  python fix_editable.py <in.pptx> <out.pptx>
