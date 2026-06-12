#!/usr/bin/env python3
"""Generates The Stack brand logo SVGs and PNG previews.

The wordmark is drawn as vector paths (no font dependency) using a custom
blocky geometric letterform system: every letter is built from stacked
rectangular bands, echoing the stack mark itself.
"""

import os

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- palette
INK = "#181511"      # near-black charcoal
CREAM = "#F4EFE4"    # warm off-white
GOLD = "#D9A13B"     # editorial gold accent
PAPER = "#F7F4EC"    # light background

# ------------------------------------------- custom letterforms (cap=100)
LETTERS = {
    "T": (76, "M0 0H76V26H51V100H25V26H0Z"),
    "H": (78, "M0 0H26V38H52V0H78V100H52V62H26V100H0Z"),
    "E": (64, "M0 0H64V24H26V39H58V61H26V76H64V100H0Z"),
    "S": (70, "M0 0H70V26H26V37H70V100H0V74H44V63H0Z"),
    "A": (80, "M0 0H80V100H54V63H26V100H0Z M26 24H54V39H26Z"),
    "C": (70, "M0 0H70V26H26V74H70V100H0Z"),
    "K": (78, "M0 0H26V35L50 0H78L45 48L78 100H50L26 64V100H0Z"),
}
TRACK = 14   # letter spacing
WORDSP = 40  # word spacing


def wordmark(text, fill):
    """Return (svg_group_content, total_width) for text at cap height 100."""
    parts, x = [], 0
    for ch in text:
        if ch == " ":
            x += WORDSP
            continue
        w, d = LETTERS[ch]
        parts.append(
            f'<path transform="translate({x},0)" d="{d}" '
            f'fill="{fill}" fill-rule="evenodd"/>'
        )
        x += w + TRACK
    return "\n".join(parts), x - TRACK


WORD_W = 716  # width of "THE STACK" at cap height 100

# ------------------------------------------------------------- stack mark
# Five offset bars: the foundation widens downward (the archive of facts),
# the gold bar near the top is the lead story — the voice being amplified.
BARS = [  # (x, y, w, gold?)
    (18, 0, 50, False),
    (10, 20, 66, True),
    (14, 40, 62, False),
    (6, 60, 74, False),
    (0, 80, 86, False),
]
MARK_W, MARK_H = 86, 94


def mark(base_fill, gold_fill=GOLD):
    rects = []
    for x, y, w, gold in BARS:
        fill = gold_fill if gold else base_fill
        rects.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="3" fill="{fill}"/>'
        )
    return "\n".join(rects)


def tagline(x, y, size, fill, anchor="start", spacing=None):
    spacing = spacing if spacing is not None else size * 0.42
    font = "Arial, Helvetica, &apos;Liberation Sans&apos;, sans-serif"
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
        f'font-weight="bold" letter-spacing="{spacing:.1f}" fill="{fill}" '
        f'text-anchor="{anchor}">REAL VOICES.  REAL IMPACT.</text>'
    )


def svg(name, width, height, body):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}">\n{body}\n</svg>\n'
    )
    path = os.path.join(OUT, name)
    with open(path, "w") as f:
        f.write(doc)
    return path


word_cream, _ = wordmark("THE STACK", CREAM)
word_ink, _ = wordmark("THE STACK", INK)

files = []

# 1. Horizontal lockup — dark -------------------------------------------
files.append(svg(
    "the-stack-logo-horizontal-dark.svg", 1000, 300, f"""
<rect width="1000" height="300" fill="{INK}"/>
<g transform="translate(70,75) scale(1.6)">{mark(CREAM)}</g>
<g transform="translate(270,76) scale(0.84)">{word_cream}</g>
{tagline(273, 226, 24, GOLD)}
"""))

# 2. Horizontal lockup — light ------------------------------------------
files.append(svg(
    "the-stack-logo-horizontal-light.svg", 1000, 300, f"""
<rect width="1000" height="300" fill="{PAPER}"/>
<g transform="translate(70,75) scale(1.6)">{mark(INK)}</g>
<g transform="translate(270,76) scale(0.84)">{word_ink}</g>
{tagline(273, 226, 24, GOLD)}
"""))

# 3. Stacked / centered — light (Cosmic-reference layout) ----------------
files.append(svg(
    "the-stack-logo-stacked-light.svg", 800, 800, f"""
<rect width="800" height="800" fill="{PAPER}"/>
<g transform="translate({400 - MARK_W * 2.2 / 2},150) scale(2.2)">{mark(INK)}</g>
<g transform="translate({400 - WORD_W * 0.72 / 2},460) scale(0.72)">{word_ink}</g>
<line x1="180" y1="585" x2="620" y2="585" stroke="{INK}" stroke-width="2" opacity="0.25"/>
{tagline(400, 632, 21, INK, anchor="middle")}
"""))

# 4. Stacked / centered — dark ------------------------------------------
files.append(svg(
    "the-stack-logo-stacked-dark.svg", 800, 800, f"""
<rect width="800" height="800" fill="{INK}"/>
<g transform="translate({400 - MARK_W * 2.2 / 2},150) scale(2.2)">{mark(CREAM)}</g>
<g transform="translate({400 - WORD_W * 0.72 / 2},460) scale(0.72)">{word_cream}</g>
<line x1="180" y1="585" x2="620" y2="585" stroke="{CREAM}" stroke-width="2" opacity="0.3"/>
{tagline(400, 632, 21, GOLD, anchor="middle")}
"""))

# 5. App icon / social avatar -------------------------------------------
files.append(svg(
    "the-stack-mark-appicon.svg", 512, 512, f"""
<rect width="512" height="512" rx="104" fill="{INK}"/>
<g transform="translate({256 - MARK_W * 3.1 / 2},{256 - MARK_H * 3.1 / 2}) scale(3.1)">{mark(CREAM)}</g>
"""))

# 6. Bare mark (transparent background) ----------------------------------
files.append(svg(
    "the-stack-mark.svg", MARK_W, MARK_H,
    f'<g>{mark(INK)}</g>'))

# ------------------------------------------------------------ PNG render
import cairosvg

for f in files:
    png = os.path.join(OUT, "png", os.path.basename(f).replace(".svg", ".png"))
    cairosvg.svg2png(url=f, write_to=png, output_width=1200)
    print("rendered", png)
