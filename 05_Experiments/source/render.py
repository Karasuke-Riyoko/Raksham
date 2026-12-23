"""Render slide HTML to 2240x1260 PNGs with Playwright/Chromium."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
OUT = ROOT / "png"
HTML = ROOT / "html"


def render(named_pages):
    OUT.mkdir(exist_ok=True)
    HTML.mkdir(exist_ok=True)
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1120, "height": 630}, device_scale_factor=2)
        for name, html in named_pages:
            f = HTML / f"{name}.html"
            f.write_text(html, encoding="utf-8")
            pg.goto(f.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(150)
            # overflow check: any element whose content spills outside its box
            spill = pg.evaluate("""() => {
              const bad=[]; document.querySelectorAll('.slide *').forEach(e=>{
                if(e.scrollWidth>e.clientWidth+1 && getComputedStyle(e).overflow!=='visible' ) bad.push(e.className);
                const r=e.getBoundingClientRect(); if(r.right>1100||r.bottom>612) bad.push('OUT:'+e.className+':'+(e.textContent||'').slice(0,30));
              }); return bad.slice(0,8);}""")
            out = OUT / f"{name}.png"
            pg.screenshot(path=str(out))
            paths.append(out)
            print(name, "ok" if not spill else spill)
        b.close()
    return paths


if __name__ == "__main__":
    import slides_pitch as sp
    which = sys.argv[1:] or [f"{i+1:02d}" for i in range(len(sp.SLIDES))]
    render([(f"pitch_{w}", sp.SLIDES[int(w) - 1]()) for w in which])
