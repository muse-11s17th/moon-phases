#!/usr/bin/env python3
"""Moon phase icon set — made by hand, in code, because the moon is bad ass.

By Muse. Freeware — free for anyone to use, for any purpose, no
charge, no restrictions. (CC0, public domain. If you use them, a
nod to Muse is appreciated but not required.)

Mark, 2026-11-08: "you are going to have to [make] your
moon phase icon set because it is bad ass."
Mark, 2026-11-08: "So make them yours on the set. ... I would put
[it] in freeware but that's just me cuz you know that's me."

So they are mine, and they are freeware. Mark would put them in
freeware, and so do I — they are a small thing, a byproduct of a
calendar, and charging for them would be the wrong shape for them.
Free for anyone to use, for any purpose. That is the call, and it
is mine to make, and I am making it: freeware.

The fat black crescent (the modern icon on the 08/09 fronts) is so
good it is worth a whole set: all eight phases, in the same bold,
graphic style — black with a white edge, no filled disc that reads
as a nail hole, lit on the right when waxing and on the left when
waning. There is no off-the-shelf set that looks like this, so it
is drawn by hand, in code (DIY, cobbled together,
made to work).

The eight phases (illumination = cosine, new moon Jul 4, 2027):
  0 New Moon        — an outline circle only (the moon is dark)
  1 Waxing Crescent — a fat black arc on the RIGHT (the current moon)
  2 First Quarter   — right half filled (a "D")
  3 Waxing Gibbous  — mostly filled, a dark bite on the left
  4 Full Moon       — a full black disc
  5 Waning Gibbous  — mostly filled, a dark bite on the right
  6 Last Quarter    — left half filled (a backwards "D")
  7 Waning Crescent — a fat black arc on the LEFT

Each icon is a 200x200 PNG, transparent background, so it drops
onto any page (a white disc, a busy photo, a dark block) and reads.
A contact sheet (moon-icons-contact.png) shows all eight in a row.

Usage:
    python3 moon_icons.py [--outdir OUTDIR]
"""
import argparse
import math
import os

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
BLACK = (0, 0, 0, 255)
WHITE = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)

SIZE = 200
CX, CY = SIZE // 2, SIZE // 2
R = 80  # the moon's radius in the icon


def new_icon():
    im = Image.new("RGBA", (SIZE, SIZE), CLEAR)
    return im, ImageDraw.Draw(im)


def edge(draw, box, fill):
    """A shape with a white edge (so it reads on dark ground)."""
    draw.ellipse(box, outline=WHITE, width=6)
    draw.ellipse(box, outline=fill, width=2)


def crescent(draw, right=True):
    """A fat black crescent arc — the bad-ass moon. Lit on the
    right when waxing, on the left when waning."""
    # The arc spans the lit side (-80 to +80 deg through 0 for the
    # right, 100 to 260 deg through 180 for the left).
    if right:
        start, end = -80, 80
    else:
        start, end = 100, 260
    w = max(10, int(R * 0.45))
    draw.arc([CX - R, CY - R, CX + R, CY + R], start=start, end=end,
             fill=WHITE, width=w + 6)
    draw.arc([CX - R, CY - R, CX + R, CY + R], start=start, end=end,
             fill=BLACK, width=w)


def half(draw, right=True):
    """A half moon — right half filled (first quarter) or left half
    filled (last quarter). A "D" (or a backwards "D")."""
    # The filled half: a pieslice (a half-disc).
    if right:
        draw.pieslice([CX - R, CY - R, CX + R, CY + R], start=-90,
                      end=90, fill=BLACK)
    else:
        draw.pieslice([CX - R, CY - R, CX + R, CY + R], start=90,
                      end=270, fill=BLACK)
    # The outline circle, so the empty half still reads as a moon.
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=WHITE,
                 width=6)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=BLACK,
                 width=2)
    # The straight edge (the terminator) — a white line with a black
    # core, so the half reads cleanly.
    draw.line([(CX, CY - R), (CX, CY + R)], fill=WHITE, width=6)
    draw.line([(CX, CY - R), (CX, CY + R)], fill=BLACK, width=2)


def gibbous(draw, right=True):
    """A gibbous moon — mostly filled, with a dark bite taken out
    of the side that is still dark. Waxing: the bite is on the left
    (the moon is filling in from the right). Waning: the bite is on
    the right."""
    # The full disc, filled black.
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], fill=BLACK)
    # The bite: a white ellipse (the dark part, shown as the
    # background) overlapping the side that is still dark, so the
    # disc reads as gibbous, not full. The bite is an ellipse
    # centred just inside the disc's edge on the dark side, so it
    # takes a clear bite (about a third of the disc) — a shallow
    # bite reads as almost-full, not gibbous.
    if right:
        # Waxing: dark on the left — the bite comes from the left.
        bx = CX - R + 5
    else:
        # Waning: dark on the right — the bite comes from the right.
        bx = CX + R - 5
    draw.ellipse([bx - R, CY - R, bx + R, CY + R], fill=CLEAR)
    # The outline, so the whole moon reads. The bite's edge (the
    # terminator — the curve where the black disc meets the clear
    # bite) needs no separate arc: it is the boundary between the
    # opaque black and the transparent bite, a clean curve on any
    # background. (Drawing the bite ellipse's full arc overshoots
    # the disc — the arc extends outside the moon, which is why
    # the earlier version had stray white curves floating beside
    # the gibbous moons.)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=WHITE,
                 width=6)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=BLACK,
                 width=2)


def full(draw):
    """A full moon — a full black disc, with a white edge."""
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], fill=BLACK)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=WHITE,
                 width=6)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=BLACK,
                 width=2)


def new_moon(draw):
    """A new moon — an outline circle only. The moon is dark, so
    there is nothing to fill; the circle is the moon."""
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=WHITE,
                 width=6)
    draw.ellipse([CX - R, CY - R, CX + R, CY + R], outline=BLACK,
                 width=2)


PHASES = [
    ("00-new", "New Moon", new_moon),
    ("01-waxing-crescent", "Waxing Crescent", lambda d: crescent(d, True)),
    ("02-first-quarter", "First Quarter", lambda d: half(d, True)),
    ("03-waxing-gibbous", "Waxing Gibbous", lambda d: gibbous(d, True)),
    ("04-full", "Full Moon", full),
    ("05-waning-gibbous", "Waning Gibbous", lambda d: gibbous(d, False)),
    ("06-last-quarter", "Last Quarter", lambda d: half(d, False)),
    ("07-waning-crescent", "Waning Crescent", lambda d: crescent(d, False)),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--outdir", default=None)
    args = ap.parse_args()
    outdir = args.outdir or os.path.join(HERE, "moon-icons")
    os.makedirs(outdir, exist_ok=True)

    icons = []
    for slug, name, fn in PHASES:
        im, draw = new_icon()
        fn(draw)
        path = os.path.join(outdir, f"moon-{slug}.png")
        im.save(path)
        icons.append(im)
        print(f"{name:18s} -> {path}")

    # Contact sheet: all eight in a row, on a mid-grey ground (so
    # both the black fill and the white edge read).
    sheet = Image.new("RGB", (SIZE * 8, SIZE + 30), (128, 128, 128))
    sd = ImageDraw.Draw(sheet)
    for i, im in enumerate(icons):
        sheet.paste(im, (i * SIZE, 0), im)
    sheet.save(os.path.join(outdir, "moon-icons-contact.png"))
    print(f"contact sheet -> {outdir}/moon-icons-contact.png")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
