#!/usr/bin/env python3
"""Workshop-and-systems pixel banner for Awesome Craft SAP. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "F": ["111", "100", "110", "100", "100"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Cool steel workshop, slate dusk (original palette, not a product colourway)
wall = ["#0c1218", "#121a22", "#18222c", "#1e2a36", "#243240", "#2a3a4a", "#304254"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
# floor
r(0, 28, W, 6, "#0a1016")
r(0, 28, W, 1, "#3a4a3a")

# Title: CRAFT SAP
title = "CRAFT SAP"
tx, ty = 32, 2


def glyph(ch, x, y, col="#f4f1e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f4f1e8")

# Status LEDs under the title
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#f5c16c", "#7dd3c0", "#9bb8d4", "#e8b298"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Workbench
r(2, 26, 96, 2, "#4a3c2a")
r(2, 28, 96, 5, "#2a2218")
r(2, 28, 96, 1, "#6a5a40")

# Left: three linked system cabinets (a landscape, not a logo)
# DEV
r(4, 16, 12, 10, "#1a2430")
r(4, 16, 12, 1, "#7dd3c0")
r(6, 18, 8, 2, "#14302c")
r(7, 18, 3, 1, "#7dd3c0", "led")
r(6, 21, 2, 1, "#86efac", "led2")
r(9, 21, 2, 1, "#86efac", "led3")
r(12, 21, 2, 1, "#64748b")
# QAS
r(18, 16, 12, 10, "#1a2430")
r(18, 16, 12, 1, "#f5c16c")
r(20, 18, 8, 2, "#302414")
r(21, 18, 3, 1, "#f5c16c", "led2")
r(20, 21, 2, 1, "#fde68a", "led")
r(23, 21, 2, 1, "#fde68a", "led3")
r(26, 21, 2, 1, "#64748b")
# PRD
r(4, 16, 1, 10, "#0f172a")
# pipes between cabinets
r(16, 20, 2, 1, "#94a3b8")
r(30, 20, 4, 1, "#94a3b8")

# A third cabinet slightly right of the pair
r(32, 14, 4, 12, "#1e293b")
r(32, 14, 4, 1, "#9bb8d4")
r(33, 16, 2, 1, "#9bb8d4", "pulse")
r(33, 18, 2, 1, "#64748b")
r(33, 20, 2, 1, "#7dd3c0", "led")
r(33, 22, 2, 1, "#64748b")

# Centre: a code terminal on the bench
r(40, 12, 28, 14, "#0b1220")
r(40, 12, 28, 1, "#f5c16c")
r(40, 12, 1, 14, "#334155")
r(67, 12, 1, 14, "#334155")
r(40, 25, 28, 1, "#334155")
# code lines (generic, not a vendor syntax)
r(43, 15, 10, 1, "#7dd3c0", "led")
r(43, 17, 16, 1, "#9bb8d4")
r(45, 19, 14, 1, "#e8b298")
r(43, 21, 8, 1, "#f5c16c", "led2")
r(52, 21, 10, 1, "#86efac")
r(43, 23, 6, 1, "#64748b")

# Right: a small tile board and a transport crate
# tiles
r(72, 13, 24, 8, "#152028")
r(72, 13, 24, 1, "#9bb8d4")
r(74, 15, 4, 4, "#1d4a44")
r(75, 16, 2, 1, "#7dd3c0", "glow")
r(80, 15, 4, 4, "#3a2e16")
r(81, 16, 2, 1, "#f5c16c", "glow2")
r(86, 15, 4, 4, "#1e3348")
r(87, 16, 2, 1, "#9bb8d4", "glow3")
r(92, 15, 2, 4, "#334155")
# crate on the bench
r(76, 22, 16, 4, "#6b4f2a")
r(76, 22, 16, 1, "#c4a574")
r(78, 23, 4, 2, "#3b2a16")
r(84, 23, 6, 2, "#4a341c")
# crate straps
r(83, 22, 1, 4, "#1f2937")

# Status bar
out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; transport released, 3 systems synced"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-sap.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
