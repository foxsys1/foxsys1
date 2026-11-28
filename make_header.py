#!/usr/bin/env python3
"""Generate the animated profile header SVGs (light + dark) from one geometry.

The dot matrix on the right echoes the contribution graph that the snake
animation later eats — same motif, no clip art.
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
X0, Y0 = 742, 52

def dots_svg(palette):
    out = []
    i = 0
    for r, row in enumerate(MATRIX):
        for c, v in enumerate(row):
            if v == 0:
                continue
            x = X0 + c * (CELL + GAP)
            y = Y0 + r * (CELL + GAP)
            delay = 0.55 + i * 0.025
            out.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="0" '
                f'fill="{palette["dots"][v-1]}" class="cell" style="animation-delay:{delay:.2f}s"/>'
            )
            i += 1
    return "\n  ".join(out)

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" width="900" height="196" viewBox="0 0 900 196" role="img" aria-labelledby="t">
  <title id="t">Muhammad Arifudin Yazid Ata — frontend engineer in Yogyakarta</title>
  <style>
    .kicker {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
              font-size: 11px; font-weight: 500; letter-spacing: 1.9px; fill: {ink3}; }}
    .name   {{ font-family: Georgia, "Times New Roman", serif; font-size: 46px;
              font-weight: 400; letter-spacing: -0.4px; fill: {ink}; }}
    .sub    {{ font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif;
              font-size: 16px; fill: {ink2}; }}
    .hair   {{ fill: {rule}; }}
    .bar    {{ fill: {accent}; transform-origin: 0 50%; transform: scaleX(0);
              animation: draw .9s cubic-bezier(.65,0,.25,1) .45s forwards; }}
    .rise   {{ opacity: 0; animation: rise .8s cubic-bezier(.2,.75,.25,1) forwards; }}
    .cell   {{ opacity: 0; animation: pop .5s cubic-bezier(.2,.9,.3,1) forwards; }}
    .d1 {{ animation-delay: .05s; }} .d2 {{ animation-delay: .18s; }}
    .d3 {{ animation-delay: .30s; }} .d4 {{ animation-delay: .42s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(9px); }}
                       to   {{ opacity: 1; transform: translateY(0); }} }}
    @keyframes draw {{ to {{ transform: scaleX(1); }} }}
    @keyframes pop  {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .rise, .cell {{ opacity: 1; animation: none; }}
      .bar {{ transform: scaleX(1); animation: none; }}
    }}
  </style>

  <rect class="hair" x="0" y="0" width="900" height="1"/>
  <text class="kicker rise d1" x="0" y="32">YOGYAKARTA, INDONESIA · UTC+7 · FRONTEND</text>
  <text class="name rise d2" x="0" y="104">Muhammad Arifudin Yazid Ata</text>
  <rect class="bar" x="0" y="126" width="72" height="3"/>
  <text class="sub rise d3" x="0" y="164">TypeScript, Next.js, and the parts nobody screenshots.</text>
  <text class="kicker rise d4" x="0" y="190">github.com/foxsys1 — open to freelance frontend work</text>
  {dots}
</svg>
"""

for name, palette in (("light", LIGHT), ("dark", DARK)):
    out = Path("assets") / f"header-{name}.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEMPLATE.format(dots=dots_svg(palette),
                                   **{k: v for k, v in palette.items() if k != "dots"}),
                   encoding="utf-8")
    print("wrote", out, out.stat().st_size, "bytes")
