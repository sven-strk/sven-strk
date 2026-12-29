#!/usr/bin/env python3
"""Builds one card-<name>.svg per repository, in the look of the banner."""
import random
from html import escape
from pathlib import Path

# file name, title, description lines, footer, language color, accent color
CARDS = [
    ("photos-screensaver", "Photos-Screensaver",
     ["Your own photos as a cinematic slideshow", "on a TV with a Raspberry Pi"],
     "HTML", "#e34c26", "#39d98a"),
]
W, H, STEP = 600, 230, 20
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

for number, (name, title, lines, footer, dot, accent) in enumerate(CARDS):
    rng = random.Random(number + 3)
    tiles = []
    for col in range(9):  # contribution tiles, denser towards the top right corner
        for row in range(5):
            if rng.random() < (col + 1) / 9 - row * .16:
                tiles.append(
                    f'<rect x="{W - 24 - (9 - col) * STEP}" y="{24 + row * STEP}" width="16" height="16" rx="3" '
                    f'opacity="{rng.choice((.15, .3, .5, .9))}" style="animation-delay:{(col + row) * .15:.2f}s"/>')
    text = "".join(f'<text x="32" y="{124 + 27 * i}" font-size="20" fill="#b3bdc9">{escape(line)}</text>'
                   for i, line in enumerate(lines))
    label = escape(f"{title}: {' '.join(lines)}", quote=True)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<style>
text{{font-family:{SANS}}}
rect[style]{{animation:p 6s ease-in-out infinite}}
@keyframes p{{0%,30%,100%{{transform:none}}15%{{transform:translateY(-5px);opacity:1}}}}
@media(prefers-reduced-motion:reduce){{rect[style]{{animation:none}}}}
</style>
<defs><radialGradient id="g" cx="1" cy="0" r="1"><stop stop-color="{accent}" stop-opacity=".28"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="16" fill="#0a0d14"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="15" fill="url(#g)" stroke="{accent}" stroke-opacity=".45" stroke-width="2"/>
<g fill="{accent}">{"".join(tiles)}</g>
<text x="32" y="80" font-size="33" font-weight="700" fill="#fff">{escape(title)}</text>
{text}
<circle cx="39" cy="193" r="7" fill="{dot}"/><text x="55" y="199" font-size="17" fill="#8b96a5">{escape(footer)}</text>
</svg>
'''
    Path(__file__).with_name(f"card-{name}.svg").write_text(svg, encoding="utf-8")
