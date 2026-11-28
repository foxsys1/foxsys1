#!/usr/bin/env python3
"""Generate the animated profile header SVGs (light + dark) from one geometry.

The dot matrix on the right echoes the contribution graph the snake later eats.

Animation is progressive enhancement: every element's *default* state is the
finished state, and the keyframes animate in from hidden. GitHub serves README
images through <img>, where CSS animations are not reliably started — with the
naive "opacity:0 / fill-forwards" pattern the header arrives blank, so the
static frame must already be the finished frame.
"""
from pathlib import Path

LIGHT = dict(ink="#17160f", ink2="#45433b", ink3="#57544a", rule="#ddd8c9", accent="#a63615",
             dots=["#ece7da", "#e3d3c6", "#d3aa95", "#bb7553", "#a63615"])
DARK = dict(ink="#f7f5ef", ink2="#c5c1b2", ink3="#9a9686", rule="#2b2a24", accent="#e0683f",
            dots=["#22211c", "#3a2c26", "#6b3b2a", "#a9532f", "#e0683f"])

# 6 x 5 matrix, 0 = empty cell, 1..5 = intensity
MATRIX = [
    [0, 1, 2, 2, 1, 0],
    [1, 2, 3, 4, 2, 1],
    [2, 3, 5, 3, 3, 2],
    [1, 2, 3, 4, 2, 1],
    [0, 1, 2, 2, 1, 0],
]
CELL, GAP = 13, 7
X0, Y0 = 746, 52


def dots_svg(palette, static=False):
    out, i = [], 0
    for r, row in enumerate(MATRIX):
        for c, v in enumerate(row):
            if v == 0:
                continue
            x, y = X0 + c * (CELL + GAP), Y0 + r * (CELL + GAP)
            delay = f' style="animation-delay:{0.55 + i * 0.025:.2f}s"' if not static else ""
            out.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="0" '
                f'fill="{palette["dots"][v - 1]}" class="cell"{delay}/>'
            )
            i += 1
    return "\n  ".join(out)


TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="196" viewBox="0 0 900 196" role="img" aria-labelledby="t">
  <title id="t">Muhammad Arifudin Yazid Ata — moving from interfaces to machine learning</title>
  <style>
    .kicker {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
              font-size: 11px; font-weight: 500; letter-spacing: 1.9px; fill: {ink3}; }}
    .name   {{ font-family: Georgia, "Times New Roman", serif; font-size: 46px;
              font-weight: 400; letter-spacing: -0.4px; fill: {ink}; }}
    .sub    {{ font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif;
              font-size: 16px; fill: {ink2}; }}
    .hair   {{ fill: {rule}; }}
    .bar    {{ fill: {accent}; transform-origin: 0 50%;{bar_anim} }}
    .rise   {{ {rise_anim} }}
    .cell   {{ {cell_anim} }}
    .d1 {{ animation-delay: .05s; }} .d2 {{ animation-delay: .16s; }}
    .d3 {{ animation-delay: .27s; }} .d4 {{ animation-delay: .38s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(9px); }} }}
    @keyframes draw {{ from {{ transform: scaleX(0); }} }}
    @keyframes pop  {{ from {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .rise, .cell, .bar {{ animation: none; }} }}
  </style>

  <rect class="hair" x="0" y="0" width="900" height="1"/>
  <text class="kicker d1" x="4" y="32">YOGYAKARTA, INDONESIA · UTC+7 · MACHINE LEARNING</text>
  <text class="name d2" x="4" y="104">Muhammad Arifudin Yazid Ata</text>
  <rect class="bar" x="4" y="126" width="72" height="3"/>
  <text class="sub d3" x="4" y="164">From interfaces to models, and honest about the numbers.</text>
  <text class="kicker d4" x="4" y="190">github.com/foxsys1 — open to ML engineering internships</text>
  {dots}
</svg>
"""

ANIMATED = dict(bar_anim="\n              animation: draw .8s cubic-bezier(.65,0,.25,1) .40s both;",
                rise_anim="animation: rise .75s cubic-bezier(.2,.75,.25,1) both;",
                cell_anim="animation: pop .5s ease-out both;")
STATIC = dict(bar_anim="", rise_anim="", cell_anim="")


def build(palette, static=False):
    fields = {k: v for k, v in palette.items() if k != "dots"}
    fields.update(STATIC if static else ANIMATED)
    return TEMPLATE.format(dots=dots_svg(palette, static=static), **fields)


if __name__ == "__main__":
    for name, palette in (("light", LIGHT), ("dark", DARK)):
        out = Path("assets") / f"header-{name}.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(build(palette), encoding="utf-8")
        Path(f"header-{name}-static.svg").write_text(build(palette, static=True), encoding="utf-8")
        print("wrote", out, out.stat().st_size, "bytes")
