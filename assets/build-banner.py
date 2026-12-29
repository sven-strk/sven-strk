#!/usr/bin/env python3
"""Builds banner.svg: a contribution graph in 3D with a name growing out of it."""
import colorsys
import random
from pathlib import Path

NAME = "SVEN"
FONT = {  # 5 x 7 pixels; add letters here to use another name
    "S": ["#####", "#....", "#....", "#####", "....#", "....#", "#####"],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".###.", "..#.."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
}
W, H = 1280, 500
MARGIN_X, MARGIN_Y = 3, 2
AX, AY, BX, BY = 37, 6, -15, 17  # screen step per column and per row
RISE, DEPTH, GAP = 26, 48, .09
QUIET = ["#1b222c"] * 6 + ["#0e4429"] * 3 + ["#006d32"] * 2 + ["#26a641"]
HUES = (.38, .80)  # green to magenta, left to right

cols = len(NAME) * 6 - 1 + 2 * MARGIN_X
rows = 7 + 2 * MARGIN_Y
OX = (W - cols * AX - rows * BX) / 2
OY = 62
rng = random.Random(4)


def shade(color, factor):
    return "#" + "".join(f"{round(int(color[i:i + 2], 16) * factor):02x}" for i in (1, 3, 5))


def lit(col, row):
    x, y = col - MARGIN_X, row - MARGIN_Y
    return 0 <= y < 7 and 0 <= x < len(NAME) * 6 - 1 and x % 6 < 5 and FONT[NAME[x // 6]][y][x % 6] == "#"


def corner(x, y, z=0):
    return f"{x * AX + y * BX:.1f} {x * AY + y * BY + z:.1f}"


a, b = GAP, 1 - GAP
top = f"M{corner(a, a)}L{corner(b, a)}L{corner(b, b)}L{corner(a, b)}Z"
front = f"M{corner(a, b)}L{corner(b, b)}L{corner(b, b, DEPTH)}L{corner(a, b, DEPTH)}Z"
side = f"M{corner(b, a)}L{corner(b, b)}L{corner(b, b, DEPTH)}L{corner(b, a, DEPTH)}Z"

blocks, sparks = [], []
for row in range(rows):  # back to front
    for col in range(cols):
        x, y = OX + col * AX + row * BX, OY + col * AY + row * BY
        delay = col * .09 + row * .05
        if lit(col, row):
            hue = HUES[0] + (HUES[1] - HUES[0]) * (col - MARGIN_X) / (cols - 2 * MARGIN_X - 1)
            color = "#" + "".join(f"{round(c * 255):02x}" for c in colorsys.hls_to_rgb(hue, .62, .88))
            kind, flash = "l", '<use href="#t" class="f" fill="#fff"/>'
            if rng.random() < .22:
                sparks.append(f'<path class="s" fill="{color}" d="M{x + 8:.0f} {y - RISE:.0f}h5v5h-5z" '
                              f'style="animation-delay:{rng.uniform(3, 9):.1f}s"/>')
        else:
            color, kind, flash = rng.choice(QUIET), "q", ""
        blocks.append(
            f'<g transform="translate({x:.1f} {y:.1f})"><g class="{kind}" style="--d:{delay:.2f}s">'
            f'<use href="#a" fill="{shade(color, .42)}"/><use href="#b" fill="{shade(color, .26)}"/>'
            f'<use href="#t" fill="{color}"/>{flash}</g></g>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME.title()}">
<style>
.l{{transform:translateY(-{RISE}px);animation:up 1s cubic-bezier(.2,1.5,.4,1) calc(var(--d) + .4s) backwards,wave 6s ease-in-out calc(var(--d) + 3s) infinite}}
.q{{animation:ripple 6s ease-in-out calc(var(--d) + 3s) infinite}}
.f{{opacity:0;animation:flash 6s ease-in-out calc(var(--d) + 3s) infinite}}
.s{{opacity:0;animation:spark 6s ease-out infinite}}
@keyframes up{{from{{transform:none}}}}
@keyframes wave{{0%,30%,100%{{transform:translateY(-{RISE}px)}}15%{{transform:translateY(-{RISE + 20}px)}}}}
@keyframes ripple{{0%,30%,100%{{transform:none}}15%{{transform:translateY(-9px)}}}}
@keyframes flash{{0%,30%,100%{{opacity:0}}15%{{opacity:.6}}}}
@keyframes spark{{0%{{opacity:0}}10%{{opacity:.9}}60%,100%{{opacity:0;transform:translateY(-90px)}}}}
@media(prefers-reduced-motion:reduce){{.l,.q,.f,.s{{animation:none}}}}
</style>
<defs>
<path id="t" d="{top}"/><path id="a" d="{front}"/><path id="b" d="{side}"/>
<radialGradient id="g1"><stop stop-color="#2ea043" stop-opacity=".34"/><stop offset="1" stop-color="#2ea043" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop stop-color="#a040e0" stop-opacity=".38"/><stop offset="1" stop-color="#a040e0" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#r)">
<path fill="#0a0d14" d="M0 0H{W}V{H}H0Z"/>
<ellipse cx="300" cy="190" rx="520" ry="300" fill="url(#g1)"/><ellipse cx="990" cy="290" rx="520" ry="310" fill="url(#g2)"/>
{"".join(blocks)}
{"".join(sparks)}
</g>
</svg>
'''
Path(__file__).with_name("banner.svg").write_text(svg, encoding="utf-8")
