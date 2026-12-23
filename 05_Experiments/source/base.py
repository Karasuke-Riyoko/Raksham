"""Shared cream design system for the Rudra deck rebuild (1120x630 @2x = 2240x1260)."""
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = ROOT / "node_modules" / "@fontsource"

PALETTES = {
    # Warm cream, with the darker-contrast tuning pass applied everywhere
    "cream": dict(
        bg="#F4F1EA", card="#EBE7DD", card2="#E4DFD2", fillA="#E2DCCD", fillB="#EFEBE1",
        box="#EDE9DF", hair="#CFC6B4", rule="#C2B9A6", rule2="#A99E88",
        ink="#1F1C17", ink2="#2A251E", ink3="#3A342B", body="#4A443B", muted="#6E6657",
        faint="#8C8372", acc="#8A6D3B", acc2="#6E552C", danger="#9C4A3C", safe="#5A7355",
        bracket="#8A6D3B", dot="#968B74", railc="#B0A58E",
    ),
}

CSS = """
@font-face{font-family:'JB';src:url('%(fonts)s/jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2');font-weight:400}
@font-face{font-family:'JB';src:url('%(fonts)s/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2');font-weight:500}
@font-face{font-family:'JB';src:url('%(fonts)s/jetbrains-mono/files/jetbrains-mono-latin-600-normal.woff2');font-weight:600}
@font-face{font-family:'JB';src:url('%(fonts)s/jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2');font-weight:700}
@font-face{font-family:'Deva';src:url('%(fonts)s/noto-sans-devanagari/files/noto-sans-devanagari-devanagari-400-normal.woff2');font-weight:400}
@font-face{font-family:'Deva';src:url('%(fonts)s/noto-sans-devanagari/files/noto-sans-devanagari-devanagari-500-normal.woff2');font-weight:500}
:root{%(vars)s}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1120px;height:630px;background:var(--bg);-webkit-font-smoothing:antialiased}
body{font-family:'Inter',sans-serif;color:var(--ink);font-feature-settings:'ss01' 0,'cv11' 0,'calt' 0}
.slide{position:relative;width:1120px;height:630px;background:var(--bg);overflow:hidden}
.mono{font-family:'JB',monospace}
.frame{position:absolute;left:22px;top:22px;right:22px;bottom:22px;border:1px solid var(--hair)}
.br{position:absolute;width:25px;height:25px;border:0 solid var(--bracket)}
.br.tl{left:21px;top:21px;border-width:2px 0 0 2px}.br.tr{right:21px;top:21px;border-width:2px 2px 0 0}
.br.bl{left:21px;bottom:21px;border-width:0 0 2px 2px}.br.brr{right:21px;bottom:21px;border-width:0 2px 2px 0}
.rail{position:absolute;left:58px;right:58px;top:44px;height:1px;background:var(--railc)}
.tick{position:absolute;top:-2px;width:5px;height:5px;margin-left:-2.5px;border-radius:50%%;background:var(--dot)}
.tick.on{top:-3.5px;width:8px;height:8px;margin-left:-4px;background:var(--acc2);box-shadow:0 0 0 3.5px rgba(138,109,59,.22)}
.label{position:absolute;left:58px;top:62px;font:700 10.5px/1 'Inter';letter-spacing:.2em;color:var(--acc);text-transform:uppercase}
h1{position:absolute;left:58px;top:90px;font-family:'Inter Display','Inter';font-weight:800;font-size:41px;line-height:1.04;letter-spacing:-.042em;color:var(--ink);max-width:640px}
.foot{position:absolute;left:58px;right:58px;top:542px;height:1px;background:var(--rule)}
.footrow{position:absolute;left:58px;right:58px;top:556px;display:flex;align-items:baseline;gap:32px}
.kick{flex:1;min-width:0;font:400 14px/1.32 'Inter';color:var(--body);letter-spacing:-.005em}
.kick b{font-weight:650;color:var(--ink)} .kick .a{color:var(--acc2);font-weight:550}
.stamp{flex:none;white-space:nowrap;font:600 12px/1 'JB';letter-spacing:.18em;color:var(--muted)}
.cap{font:700 9.5px/1.2 'Inter';letter-spacing:.18em;text-transform:uppercase;color:var(--faint)}
.capa{color:var(--acc)} .capd{color:var(--danger)} .caps{color:var(--safe)}
.num{font-family:'JB';font-weight:500;color:var(--faint);font-size:10.5px;letter-spacing:.06em}
.arrow{color:var(--rule2);font-size:15px}
.t{font-weight:600;color:var(--ink3);letter-spacing:-.01em}
.s{font-weight:400;color:var(--body)}
.box{background:var(--box);border:1px solid var(--rule);border-radius:10px}
.pill{display:inline-block;font:500 9px/1 'JB';letter-spacing:.02em;color:var(--ink3);border:1px solid var(--rule);border-radius:4px;padding:5px 8px;background:var(--fillB)}
.deva{font-family:'Deva','Inter';}
.cbox{position:relative;isolation:isolate;padding:11px 15px 12px}
.cbox::before,.cbox::after{content:'';position:absolute;z-index:-1}
.cbox::before{inset:0;background:var(--rule);clip-path:polygon(10px 0,calc(100%% - 10px) 0,100%% 10px,100%% calc(100%% - 10px),calc(100%% - 10px) 100%%,10px 100%%,0 calc(100%% - 10px),0 10px)}
.cbox::after{inset:1px;background:var(--box);clip-path:polygon(9.6px 0,calc(100%% - 9.6px) 0,100%% 9.6px,100%% calc(100%% - 9.6px),calc(100%% - 9.6px) 100%%,9.6px 100%%,0 calc(100%% - 9.6px),0 9.6px)}
.slide,.slide *{font-feature-settings:'ss01' 0,'cv11' 0,'calt' 0 !important}
"""


def css(palette="cream"):
    p = PALETTES[palette]
    v = "".join(f"--{k}:{val};" for k, val in p.items())
    return CSS % {"fonts": FONTS.as_uri(), "vars": v}


def chrome(n_ticks, active, label):
    ticks = "".join(
        f'<div class="tick{" on" if i == active else ""}" style="left:{(i / (n_ticks - 1)) * 100 if n_ticks > 1 else 0:.4f}%"></div>'
        for i in range(n_ticks)
    )
    return (
        '<div class="frame"></div>'
        '<div class="br tl"></div><div class="br tr"></div><div class="br bl"></div><div class="br brr"></div>'
        f'<div class="rail">{ticks}</div>'
        f'<div class="label">{label}</div>'
    )


def foot(kicker, stamp="RUDRA · TEAM HAVOC", top=577, rule=569):
    """Bottom rule, then the kicker and the stamp sharing one baseline."""
    return (
        f'<div class="foot" style="top:{rule}px"></div>'
        f'<div class="footrow" style="top:{top}px"><div class="kick">{kicker}</div>'
        f'<div class="stamp">{stamp}</div></div>'
    )


def chrome_leaf(label):
    """Appendix only: a leaf vine in place of the progress rail (it is not part of the 10-slide sequence)."""
    w = 1004
    leaves = ""
    c = w / 2
    x = 6
    i = 0
    while x < w - 16:
        if abs(x + 7 - c) > 34:
            k = 1 if x + 7 > c else -1          # leaves grow outward from the centre bead
            b0 = x if k == 1 else x + 15         # base of the leaf on the stem
            up = i % 2 == 0
            y1, y2, y3 = (3.2, 0.8, 1.4) if up else (12.8, 15.2, 14.6)
            ya, yb = (5.6, 8.2) if up else (10.4, 7.8)
            d = (f"M{b0} 8 C{b0 + 2 * k} {y1} {b0 + 8 * k} {y2} {b0 + 15 * k} {y3} "
                 f"C{b0 + 12 * k} {ya} {b0 + 6 * k} {yb} {b0} 8Z")
            leaves += f'<path d="{d}" fill="var(--acc)" fill-opacity="{0.66 if up else 0.5}"/>'
            leaves += (f'<path d="M{b0} 8 Q{b0 + 7 * k} {4.6 if up else 11.4} {b0 + 13 * k} {2.2 if up else 13.8}" '
                       f'fill="none" stroke="var(--bg)" stroke-width=".7" stroke-opacity=".8"/>')
            i += 1
        x += 22
    c = w / 2
    orn = (f'<rect x="{c - 30}" y="0" width="60" height="16" fill="var(--bg)"/>'
           f'<circle cx="{c}" cy="8" r="5.2" fill="none" stroke="var(--acc2)" stroke-width="1.2"/>'
           f'<circle cx="{c}" cy="8" r="1.8" fill="var(--acc2)"/>'
           f'<circle cx="{c - 14}" cy="8" r="2.2" fill="var(--acc)" fill-opacity=".7"/>'
           f'<circle cx="{c + 14}" cy="8" r="2.2" fill="var(--acc)" fill-opacity=".7"/>')
    svg = (f'<svg style="position:absolute;left:58px;top:36px" width="{w}" height="16" viewBox="0 0 {w} 16">'
           f'<line x1="0" y1="8" x2="{w}" y2="8" stroke="var(--railc)" stroke-width="1"/>{leaves}{orn}</svg>')
    return (
        '<div class="frame"></div>'
        '<div class="br tl"></div><div class="br tr"></div><div class="br bl"></div><div class="br brr"></div>'
        f'{svg}<div class="label">{label}</div>'
    )


def page(body, extra_css="", palette="cream"):
    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<style>{css(palette)}{extra_css}</style></head>"
        f"<body><div class='slide'>{body}</div></body></html>"
    )
