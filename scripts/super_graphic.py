#!/usr/bin/env python3
"""Generate BNI super graphics as SVG.

Geometry is measured from the BNI Brand Guide 2020, p.17.

Primary super graphic — red right triangle plus grey wedge, bbox ratio 1.75:1
  red:   right angle at the bottom-right, hypotenuse at 45 degrees
  grey:  top edge at ~17.5 degrees, right tip sitting on the red hypotenuse,
         left tip flush with the baseline

Secondary super graphic — 45 degree isosceles right triangle, red or white,
  right angle parked in one corner of the canvas.

Usage
    python3 super_graphic.py --kind primary --width 1920 --height 1080 \
        --corner br --scale 0.42 --out graphic.svg
    python3 super_graphic.py --kind secondary --width 1080 --height 1350 \
        --corner tl --scale 0.38 --color red --out corner.svg
    python3 super_graphic.py --kind primary --width 3600 --height 600 \
        --corner br --scale 0.5 --units mm --out banner.svg
"""

import argparse
import sys

RED = "#C8102E"
GREY = "#C8C9C7"
WHITE = "#FFFFFF"

# Primary graphic, normalised to its own bounding box (w = 1.0, h = 1.0).
# Origin top-left, y grows downward. Ratio w:h = 1.75:1.
PRIMARY_RATIO = 1.75
RED_BASE_LEFT = 0.417       # where the red triangle meets the baseline
GREY_TIP_X = 0.611          # grey top-right tip, on the red hypotenuse
GREY_TIP_Y = 0.663

CORNERS = ("br", "bl", "tr", "tl")


def primary_paths(w, h):
    """Red and grey polygons for a primary graphic of bbox w x h."""
    red = [(w, 0.0), (w, h), (RED_BASE_LEFT * w, h)]
    grey = [(0.0, h), (GREY_TIP_X * w, GREY_TIP_Y * h), (RED_BASE_LEFT * w, h)]
    return red, grey


def secondary_path(size):
    """Right triangle with the right angle at the top-left of a size x size box."""
    return [(0.0, 0.0), (size, 0.0), (0.0, size)]


def flip(points, w, h, corner):
    """Map points authored for the bottom-right corner onto the chosen corner."""
    fx = corner in ("bl", "tl")
    fy = corner in ("tr", "tl")
    return [((w - x) if fx else x, (h - y) if fy else y) for x, y in points]


def place(points, canvas_w, canvas_h, box_w, box_h, corner):
    """Offset a corner-local shape to its place on the canvas."""
    dx = 0.0 if corner in ("bl", "tl") else canvas_w - box_w
    dy = 0.0 if corner in ("tr", "tl") else canvas_h - box_h
    return [(x + dx, y + dy) for x, y in points]


def poly(points, fill, opacity=None):
    pts = " ".join(f"{x:.3f},{y:.3f}" for x, y in points)
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'  <polygon points="{pts}" fill="{fill}"{op}/>'


def build(kind, width, height, corner, scale, color, units):
    if corner not in CORNERS:
        raise SystemExit(f"--corner must be one of {', '.join(CORNERS)}")
    if not 0 < scale <= 1:
        raise SystemExit("--scale must be greater than 0 and at most 1")

    body = []
    if kind == "primary":
        if corner in ("tr", "tl"):
            print("warning: the primary super graphic belongs at the bottom of the "
                  "canvas (--corner br or bl). A top corner flips it so the growth "
                  "line falls instead of rises.", file=sys.stderr)
        box_w = width * scale
        box_h = box_w / PRIMARY_RATIO
        if box_h > height:
            box_h = height
            box_w = box_h * PRIMARY_RATIO
        red, grey = primary_paths(box_w, box_h)
        for pts, fill in ((grey, GREY), (red, RED)):
            pts = flip(pts, box_w, box_h, corner)
            pts = place(pts, width, height, box_w, box_h, corner)
            body.append(poly(pts, fill))
    elif kind == "secondary":
        size = min(width, height) * scale
        fill = {"red": RED, "white": WHITE}[color]
        pts = secondary_path(size)
        # authored with the right angle top-left; remap to the requested corner
        fx = corner in ("tr", "br")
        fy = corner in ("bl", "br")
        pts = [((size - x) if fx else x, (size - y) if fy else y) for x, y in pts]
        pts = place(pts, width, height, size, size, corner)
        body.append(poly(pts, fill))
    else:
        raise SystemExit("--kind must be primary or secondary")

    unit = {"px": "", "mm": "mm", "pt": "pt"}[units]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width:g}{unit}" height="{height:g}{unit}" '
        f'viewBox="0 0 {width:g} {height:g}">\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate a BNI super graphic as SVG.")
    p.add_argument("--kind", default="primary", choices=["primary", "secondary"])
    p.add_argument("--width", type=float, required=True, help="canvas width")
    p.add_argument("--height", type=float, required=True, help="canvas height")
    p.add_argument("--corner", default="br", choices=list(CORNERS),
                   help="br bl tr tl (default br; primary belongs at the bottom)")
    p.add_argument("--scale", type=float, default=0.42,
                   help="primary: share of canvas width; secondary: share of the short side")
    p.add_argument("--color", default="red", choices=["red", "white"],
                   help="secondary graphic colour (default red)")
    p.add_argument("--units", default="px", choices=["px", "mm", "pt"])
    p.add_argument("--out", help="output path; omit to print to stdout")
    a = p.parse_args(argv)

    svg = build(a.kind, a.width, a.height, a.corner, a.scale, a.color, a.units)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(svg)


if __name__ == "__main__":
    main()
