#!/usr/bin/env python3
"""news-image-20261128 r1 — one-page newspaper, Saturday 28 November 2026.

Fresh implementation (r1 for this bounty). Deterministic: no randomness,
no network, fixed fonts, fixed layout. Output: entry.png, 1024x1024.

Layout (1024x1024, margin 24):
  masthead (date + count, title, trio sub, red day-purity assertion)
  trio: 3 panels, 318x206 (scene, headline, deck, hairline, NUMBER on its
        own line, label below, pill row + 28 NOV tag)
  rows: 2 x 5 panels, 188x158 (same structure, smaller type)
  ALSO: 22 rows in 2 columns + map on the right
  DATE CHECK (red frame): 6 left-out stories, all dated
  THE DAY IN UTC: 7 beats
  region bar + footer (wires cutoff + HOW SURE legend)

Readability rules (from the 20261127 r4/r5 mocks): numbers never merge
with neighbouring text — hairline between deck and number, number on its
own line, label below; ambiguous numbers spelled out in words
("18 TO 3", "ABOUT 20", "KMT 11 · DPP 10"); decks one short line;
no tiny italic footer sentence; bold masthead sub.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import (ALSO, ALL_DRAWN, CUTOFF_UTC, DATE_CHECK, PINS, REGIONS,
                  ROWS, TRIO, UTC_BEATS)

W, H = 1024, 1024
M = 24
CW = W - 2 * M

PAPER = (246, 241, 229)
PANEL = (255, 253, 246)
INK = (25, 25, 25)
GREY = (110, 105, 92)
RED = (179, 39, 30)
BLUE = (31, 78, 121)
GREEN = (46, 125, 50)
BORDER = (206, 198, 178)
SEA = (214, 226, 232)
LAND = (232, 226, 205)

FDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF = "LiberationSerif-Regular.ttf"
SERIF_B = "LiberationSerif-Bold.ttf"
SANS = "LiberationSans-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"

PILL_FILL = {
    "CONFIRMED": (46, 125, 50),
    "OFFICIAL": (31, 78, 121),
    "REPORTED": (109, 76, 65),
    "CLAIM": (179, 39, 30),
    "FORECAST": (123, 31, 162),
}
REGION_FILL = [
    (31, 78, 121), (179, 39, 30), (46, 125, 50), (150, 100, 10),
    (123, 31, 162), (0, 121, 107), (109, 76, 65), (84, 110, 122),
    (140, 140, 140), (90, 60, 120), (170, 80, 40),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(text, name, start, max_w):
    """Largest font size <= start whose text fits max_w."""
    size = start
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    while size > 8:
        f = font(name, size)
        if probe.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(name, 8)


def burst(d, cx, cy, r, core, spike):
    for dx, dy in [(0, -1), (0.7, -0.7), (1, 0), (0.7, 0.7),
                   (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7)]:
        d.line([cx, cy, cx + dx * r, cy + dy * r], fill=spike, width=3)
    d.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35],
              fill=core)


# ------------------------------------------------------------------- scenes
def scene_school(d, x, y, w, h):
    # night sky, schoolhouse left, blast at the depot right
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    for fx, fy in [(0.12, 0.2), (0.3, 0.12), (0.5, 0.25), (0.7, 0.14)]:
        d.ellipse([x + w * fx, y + h * fy, x + w * fx + 2, y + h * fy + 2],
                  fill=(255, 255, 255))
    d.rectangle([x + w * 0.06, y + h * 0.55, x + w * 0.46, y + h * 0.95],
                fill=(200, 180, 140))
    d.polygon([(x + w * 0.02, y + h * 0.55), (x + w * 0.26, y + h * 0.35),
               (x + w * 0.50, y + h * 0.55)], fill=(150, 60, 50))
    for i in range(3):
        d.rectangle([x + w * (0.11 + i * 0.12), y + h * 0.65,
                     x + w * (0.17 + i * 0.12), y + h * 0.82],
                    fill=(40, 50, 70))
    d.rectangle([x + w * 0.62, y + h * 0.60, x + w * 0.90, y + h * 0.95],
                fill=(90, 85, 75))
    burst(d, x + w * 0.76, y + h * 0.42, 15, (255, 200, 0), (255, 140, 0))


def scene_ballot(d, x, y, w, h):
    # ballot box left, white ballot paper in the slot, big check right
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 242))
    # paper sticking out of the slot
    d.rectangle([x + w * 0.20, y + h * 0.06, x + w * 0.38, y + h * 0.42],
                fill=(255, 253, 246), outline=(25, 25, 25), width=1)
    d.line([x + w * 0.24, y + h * 0.18, x + w * 0.34, y + h * 0.18],
           fill=(120, 120, 120), width=1)
    d.line([x + w * 0.24, y + h * 0.28, x + w * 0.34, y + h * 0.28],
           fill=(120, 120, 120), width=1)
    # box
    d.rectangle([x + w * 0.10, y + h * 0.38, x + w * 0.48, y + h * 0.92],
                fill=(31, 78, 121))
    d.rectangle([x + w * 0.10, y + h * 0.38, x + w * 0.48, y + h * 0.46],
                fill=(25, 60, 95))
    # check mark, right side
    d.line([x + w * 0.56, y + h * 0.58, x + w * 0.68, y + h * 0.78],
           fill=(46, 125, 50), width=6)
    d.line([x + w * 0.68, y + h * 0.78, x + w * 0.94, y + h * 0.28],
           fill=(46, 125, 50), width=6)
    # two party bars along the bottom
    d.rectangle([x + w * 0.52, y + h * 0.90, x + w * 0.94, y + h * 0.97],
                fill=(200, 195, 180))
    d.rectangle([x + w * 0.52, y + h * 0.90, x + w * 0.74, y + h * 0.97],
                fill=(179, 39, 30))


def scene_parliament(d, x, y, w, h):
    # hemicycle: dome + seat arc, red majority wedge
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 210))
    d.pieslice([x + w * 0.30, y + h * 0.06, x + w * 0.70, y + h * 0.72],
               180, 360, fill=(120, 110, 90))
    d.rectangle([x + w * 0.26, y + h * 0.52, x + w * 0.74, y + h * 0.92],
                fill=(150, 140, 115))
    for i in range(5):
        d.rectangle([x + w * (0.30 + i * 0.08), y + h * 0.60,
                     x + w * (0.34 + i * 0.08), y + h * 0.88],
                    fill=(232, 228, 210))
    # hemicycle seat dots above the building
    for i, fx in enumerate([0.18, 0.30, 0.42, 0.54, 0.66, 0.78, 0.88]):
        d.ellipse([x + w * fx - 2, y + h * 0.30 - 2, x + w * fx + 2,
                   y + h * 0.30 + 2],
                  fill=(179, 39, 30) if i < 4 else (31, 78, 121))
    d.rectangle([x + w * 0.08, y + h * 0.90, x + w * 0.92, y + h * 0.98],
                fill=(200, 195, 180))
    d.rectangle([x + w * 0.08, y + h * 0.90, x + w * 0.56, y + h * 0.98],
                fill=(179, 39, 30))


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    for fx, fy in [(0.25, 0.3), (0.55, 0.55), (0.8, 0.25)]:
        cx, cy = x + w * fx, y + h * fy
        d.ellipse([cx - 6, cy - 3, cx + 6, cy + 3], fill=(200, 200, 210))
        d.line([cx - 12, cy - 6, cx + 12, cy - 6], fill=(150, 150, 165),
               width=2)
        d.line([cx - 12, cy + 6, cx + 12, cy + 6], fill=(150, 150, 165),
               width=2)
    for fx, fy in [(0.4, 0.75), (0.7, 0.7)]:
        cx, cy = x + w * fx, y + h * fy
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 140, 0))


def scene_missile(d, x, y, w, h):
    # city skyline at night, interceptor streak + burst
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    for i, hh in enumerate([0.55, 0.75, 0.62, 0.85, 0.68]):
        d.rectangle([x + w * (0.04 + i * 0.19), y + h * (1 - hh),
                     x + w * (0.20 + i * 0.19), y + h],
                    fill=(60, 66, 80))
    d.line([x + w * 0.10, y + h * 0.85, x + w * 0.82, y + h * 0.25],
           fill=(255, 200, 0), width=3)
    burst(d, x + w * 0.82, y + h * 0.25, 11, (255, 255, 255),
          (255, 200, 0))


def scene_cross(d, x, y, w, h):
    # clinic: white wall, red cross, two stretchers
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 236))
    d.rectangle([x + w * 0.08, y + h * 0.30, x + w * 0.92, y + h * 0.92],
                fill=(255, 255, 255), outline=(180, 180, 180), width=1)
    d.rectangle([x + w * 0.42, y + h * 0.10, x + w * 0.58, y + h * 0.42],
                fill=(179, 39, 30))
    d.rectangle([x + w * 0.32, y + h * 0.20, x + w * 0.68, y + h * 0.32],
                fill=(179, 39, 30))
    d.rectangle([x + w * 0.16, y + h * 0.72, x + w * 0.84, y + h * 0.80],
                fill=(31, 78, 121))


def scene_wedding(d, x, y, w, h):
    # marquee tent + string lights, smoke above
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 214))
    d.polygon([(x + w * 0.10, y + h * 0.55), (x + w * 0.50, y + h * 0.15),
               (x + w * 0.90, y + h * 0.55)], fill=(179, 39, 30))
    d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.90, y + h * 0.92],
                fill=(255, 250, 235))
    for i in range(4):
        d.rectangle([x + w * (0.16 + i * 0.18), y + h * 0.58,
                     x + w * (0.22 + i * 0.18), y + h * 0.90],
                    fill=(240, 232, 214))
    d.ellipse([x + w * 0.70, y + h * 0.06, x + w * 0.86, y + h * 0.22],
              fill=(150, 150, 150))
    d.ellipse([x + w * 0.78, y + h * 0.02, x + w * 0.94, y + h * 0.18],
              fill=(170, 170, 170))


def scene_defence(d, x, y, w, h):
    # flag on a pole + shield, dark blue field
    d.rectangle([x, y, x + w, y + h], fill=(222, 228, 232))
    d.rectangle([x + w * 0.14, y + h * 0.12, x + w * 0.18, y + h * 0.92],
                fill=(60, 60, 60))
    d.polygon([(x + w * 0.18, y + h * 0.12), (x + w * 0.72, y + h * 0.22),
               (x + w * 0.18, y + h * 0.38)], fill=(179, 39, 30))
    d.polygon([(x + w * 0.18, y + h * 0.38), (x + w * 0.72, y + h * 0.48),
               (x + w * 0.18, y + h * 0.60)], fill=(31, 78, 121))
    d.polygon([(x + w * 0.72, y + h * 0.55), (x + w * 0.90, y + h * 0.62),
               (x + w * 0.90, y + h * 0.80), (x + w * 0.81, y + h * 0.92),
               (x + w * 0.72, y + h * 0.80)], fill=(46, 125, 50))


def scene_market(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 210))
    d.polygon([(x + w * 0.15, y + h * 0.30), (x + w * 0.5, y + h * 0.08),
               (x + w * 0.85, y + h * 0.30)], fill=(120, 110, 90))
    d.rectangle([x + w * 0.15, y + h * 0.30, x + w * 0.85, y + h * 0.92],
                fill=(150, 140, 115))
    for i in range(4):
        d.rectangle([x + w * (0.22 + i * 0.15), y + h * 0.38,
                     x + w * (0.28 + i * 0.15), y + h * 0.88],
                    fill=(232, 228, 210))
    pts = [(x + w * f, y + h * (0.80 - 0.55 * f)) for f in
           [0.0, 0.25, 0.5, 0.75, 1.0]]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(46, 125, 50), width=3)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 210))
    d.line([x + w * 0.25, y + h * 0.70, x + w * 0.65, y + h * 0.30],
           fill=(90, 60, 30), width=5)
    d.rectangle([x + w * 0.58, y + h * 0.18, x + w * 0.82, y + h * 0.38],
                fill=(90, 60, 30))
    d.rectangle([x + w * 0.15, y + h * 0.82, x + w * 0.45, y + h * 0.92],
                fill=(60, 60, 60))
    d.line([x + w * 0.78, y + h * 0.55, x + w * 0.78, y + h * 0.88],
           fill=(60, 60, 60), width=2)
    d.line([x + w * 0.66, y + h * 0.60, x + w * 0.90, y + h * 0.60],
           fill=(60, 60, 60), width=2)


def scene_parade(d, x, y, w, h):
    # pale sky, three balloons + crowd band below
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    for fx, fy, c in [(0.22, 0.35, (179, 39, 30)), (0.50, 0.25, (255, 200, 0)),
                      (0.78, 0.38, (31, 78, 121))]:
        cx, cy = x + w * fx, y + h * fy
        d.ellipse([cx - 13, cy - 16, cx + 13, cy + 16], fill=c)
        d.line([cx, cy + 16, cx, y + h * 0.78], fill=(90, 90, 90), width=1)
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(60, 60, 60))
    for i in range(6):
        d.ellipse([x + w * (0.06 + i * 0.16), y + h * 0.82,
                   x + w * (0.12 + i * 0.16), y + h * 0.88],
                  fill=(200, 200, 200))


def scene_oil(d, x, y, w, h):
    # sea, offshore platform, derrick
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(31, 78, 121))
    d.rectangle([x + w * 0.15, y + h * 0.55, x + w * 0.85, y + h * 0.66],
                fill=(90, 90, 90))
    d.line([x + w * 0.30, y + h * 0.55, x + w * 0.45, y + h * 0.18],
           fill=(60, 60, 60), width=3)
    d.line([x + w * 0.60, y + h * 0.55, x + w * 0.45, y + h * 0.18],
           fill=(60, 60, 60), width=3)
    d.line([x + w * 0.30, y + h * 0.55, x + w * 0.60, y + h * 0.55],
           fill=(60, 60, 60), width=3)
    for fx in (0.35, 0.5, 0.65):
        d.line([x + w * fx, y + h * 0.20, x + w * fx, y + h * 0.55],
               fill=(60, 60, 60), width=2)


def scene_helicopter(d, x, y, w, h):
    # mountain valley, helicopter silhouette with rotor
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.25),
               (x + w * 0.70, y + h)], fill=(150, 160, 140))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.80, y + h * 0.35),
               (x + w, y + h)], fill=(120, 135, 115))
    cx, cy = x + w * 0.50, y + h * 0.42
    d.ellipse([cx - 16, cy - 8, cx + 16, cy + 8], fill=(40, 40, 48))
    d.line([cx + 14, cy, cx + 30, cy - 4], fill=(40, 40, 48), width=3)
    d.line([cx - 30, cy - 14, cx + 30, cy - 14], fill=(25, 25, 25), width=3)
    d.line([cx - 8, cy + 8, cx - 4, cy + 18], fill=(40, 40, 48), width=3)
    d.line([cx + 8, cy + 8, cx + 4, cy + 18], fill=(40, 40, 48), width=3)


SCENES = {
    "school": scene_school, "ballot": scene_ballot,
    "parliament": scene_parliament, "drones": scene_drones,
    "missile": scene_missile, "cross": scene_cross,
    "wedding": scene_wedding, "defence": scene_defence,
    "market": scene_market, "court": scene_court,
    "parade": scene_parade, "oil": scene_oil,
    "helicopter": scene_helicopter,
}


def pill(d, x, y, text, size, fill=None, outline=None, fg=None):
    f = font(SANS_B, size)
    tw = d.textlength(text, font=f)
    pad = 5
    box = [x, y, x + tw + pad * 2, y + size + 7]
    if fill is not None:
        d.rounded_rectangle(box, radius=3, fill=fill)
    if outline is not None:
        d.rounded_rectangle(box, radius=3, outline=outline, width=1)
    d.text((x + pad, y + 3), text, font=f,
           fill=fg if fg is not None else (255, 255, 255))
    return box[2] - box[0]


def draw_panel(d, s, x, y, w, h, trio):
    """One drawn story panel. Number on its own line, label below it,
    hairline rule between deck and number. Sources live in NOTES.md."""
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=BORDER, width=1)
    pad = 10 if trio else 6
    ix, iw = x + pad, w - 2 * pad
    cur = y + pad
    num_f = font(SANS_B, 13 if trio else 11)
    d.text((ix, cur), str(s["n"]), font=num_f, fill=RED)
    city_f = font(SANS_B, 10 if trio else 8)
    d.text((ix + 22, cur + (2 if trio else 1)), s["city"], font=city_f,
           fill=GREY)
    cur += 18 if trio else 15
    sh = 40 if trio else 26
    SCENES[s["scene"]](d, ix, cur, iw, sh)
    cur += sh + 6 if trio else sh + 5
    hf = font(SERIF_B, 20 if trio else 15)
    lines = wrap(d, s["headline"], hf, iw)[:2]
    for ln in lines:
        d.text((ix, cur), ln, font=hf, fill=INK)
        cur += (22 if trio else 17)
    df = font(SANS, 12 if trio else 11)
    deck = s["deck"]
    while d.textlength(deck, font=df) > iw and len(deck) > 8:
        deck = deck[:-1].rstrip()
    d.text((ix, cur), deck, font=df, fill=(60, 58, 50))
    cur += 14 if trio else 13
    d.line([ix, cur + 3, ix + iw, cur + 3], fill=BORDER, width=1)
    cur += 6 if trio else 5
    nf = fit_font(s["number"], SANS_B, 26 if trio else 19, iw)
    d.text((ix, cur), s["number"], font=nf, fill=INK)
    cur += (26 if trio else 20)
    lf = font(SANS_B, 10 if trio else 9)
    label = s["number_label"]
    while d.textlength(label, font=lf) > iw and len(label) > 8:
        label = label[:-1].rstrip()
    d.text((ix, cur), label, font=lf, fill=GREY)
    py = y + h - pad - (15 if trio else 14)
    pill(d, ix, py, s["pill"], 9 if trio else 8,
         fill=PILL_FILL[s["pill"]])
    pill(d, ix + iw - 52, py, "28 NOV", 9 if trio else 8, outline=RED,
         fg=RED)


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=BORDER, width=1)
    conts = [
        [(6, 30), (60, 20), (84, 40), (64, 68), (26, 60), (10, 44)],
        [(76, 94), (102, 88), (110, 120), (94, 150), (80, 120)],
        [(138, 28), (166, 22), (170, 44), (150, 50), (136, 38)],
        [(144, 60), (176, 54), (186, 94), (166, 130), (148, 98)],
        [(170, 20), (250, 14), (270, 36), (238, 64), (196, 60),
         (176, 42)],
        [(236, 114), (266, 108), (272, 132), (242, 138)],
    ]
    for poly in conts:
        pts = [(x + px * w / 300.0, y + 6 + py * (h - 6) / 160.0)
               for px, py in poly]
        d.polygon(pts, fill=LAND, outline=(190, 182, 160))
    placed = []
    for n in sorted(PINS):
        lon, lat = PINS[n]
        px = x + (lon + 170) / 360.0 * w
        py = y + 6 + (75 - lat) / 130.0 * (h - 6)
        tx, ty = px, py
        for dx, dy in [(0, 0), (14, -12), (-14, -12), (14, 12), (-14, 12),
                       (0, -16), (0, 16), (18, 0), (-18, 0)]:
            cx, cy = px + dx, py + dy
            if not (x + 8 <= cx <= x + w - 8 and y + 10 <= cy <= y + h - 8):
                continue
            if all((cx - qx) ** 2 + (cy - qy) ** 2 >= 15 ** 2
                   for qx, qy in placed):
                tx, ty = cx, cy
                break
        if (tx, ty) != (px, py):
            d.line([px, py, tx, ty], fill=INK, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        placed.append((tx, ty))
        d.ellipse([tx - 8, ty - 8, tx + 8, ty + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        tf = font(SANS_B, 9)
        tw = d.textlength(str(n), font=tf)
        d.text((tx - tw / 2, ty - 5), str(n), font=tf,
               fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 12
    d.text((M, y), "SATURDAY 28 NOVEMBER 2026", font=font(SERIF_B, 22),
           fill=INK)
    cnt = "35 STORIES · 19 FIELDS · 11 REGIONS"
    cf = font(SANS_B, 12)
    d.text((W - M - d.textlength(cnt, font=cf), y + 6), cnt, font=cf,
           fill=INK)
    y += 30
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 52)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf,
           fill=INK)
    y += 56
    sub = ("School blast · Taiwan votes · Victoria — "
           "Saturday 28 November 2026")
    sf = font(SANS_B, 15)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf,
           fill=INK)
    y += 19
    rule = ("EVERY STORY HERE HAPPENED, OR WAS FIRST REPORTED, "
            "ON SATURDAY 28 NOVEMBER 2026")
    rf = font(SANS_B, 13)
    d.text(((W - d.textlength(rule, font=rf)) / 2, y), rule, font=rf,
           fill=RED)
    y += 17
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 8
    tw, gap = 318, 11
    for i, s in enumerate(TRIO):
        draw_panel(d, s, M + i * (tw + gap), y, tw, 206, trio=True)
    y += 206 + 8
    rw, rgap = 188, 9
    for r in range(2):
        for c in range(5):
            s = ROWS[r * 5 + c]
            draw_panel(d, s, M + c * (rw + rgap), y, rw, 158, trio=False)
        y += 158 + 8
    d.text((M, y), "ALSO ON SATURDAY 28 NOVEMBER",
           font=font(SANS_B, 13), fill=INK)
    d.text((W - M - 328, y), "WHERE IT HAPPENED",
           font=font(SANS_B, 13), fill=INK)
    y += 20
    also_y = y
    af = font(SANS, 10)
    ab = font(SANS_B, 10)
    for col in range(2):
        cx = M + col * 328
        for r in range(11):
            n, city, head, pl, _region, _field, _src = ALSO[col * 11 + r]
            ry = also_y + r * 14
            d.text((cx, ry), "%d" % n, font=ab, fill=RED)
            line = "%s — %s" % (city, head)
            while d.textlength(line, font=af) > 215 and len(line) > 8:
                line = line[:-1].rstrip()
            d.text((cx + 22, ry), line, font=af, fill=INK)
            pf = font(SANS_B, 7)
            pw = d.textlength(pl, font=pf) + 8
            px = cx + 300 - pw
            d.rounded_rectangle([px, ry, px + pw, ry + 11], radius=2,
                                fill=PILL_FILL[pl])
            d.text((px + 4, ry + 1), pl, font=pf, fill=(255, 255, 255))
    draw_map(d, W - M - 328, also_y, 328, 164)
    y = also_y + 164 + 8
    d.rectangle([M, y, W - M, y + 56], outline=RED, width=2)
    d.text((M + 8, y + 4), "DATE CHECK — WHAT WE LEFT OUT (NOT 28 NOV)",
           font=font(SANS_B, 11), fill=RED)
    dcf = font(SANS, 10)
    for i, item in enumerate(DATE_CHECK):
        col, row = i % 2, i // 2
        d.text((M + 8 + col * 488, y + 22 + row * 11), "• " + item,
               font=dcf, fill=INK)
    y += 56 + 6
    d.text((M, y), "THE DAY IN UTC —", font=font(SANS_B, 12), fill=INK)
    uf = font(SANS, 12)
    line1 = "  ".join("%s %s" % b for b in UTC_BEATS[:4])
    line2 = "  ".join("%s %s" % b for b in UTC_BEATS[4:])
    d.text((M + 150, y), line1, font=uf, fill=INK)
    y += 14
    d.text((M + 150, y), line2, font=uf, fill=INK)
    y += 16
    total = sum(c for _, c in REGIONS)
    bx = M
    for (name, c), fill in zip(REGIONS, REGION_FILL):
        seg = int(round(c / total * CW))
        d.rectangle([bx, y, bx + seg, y + 12], fill=fill)
        nf = font(SANS_B, 9)
        d.text((bx + seg / 2 - d.textlength(str(c), font=nf) / 2, y + 1),
               str(c), font=nf, fill=(255, 255, 255))
        bx += seg
    y += 12 + 4
    ff = font(SANS, 9)
    foot1 = ("Wires read up to %s UTC — HOW SURE: CONFIRMED verified · "
             "OFFICIAL statement · REPORTED wires · CLAIM unverified · "
             "FORECAST projection" % CUTOFF_UTC)
    d.text((M, y), foot1, font=ff, fill=GREY)
    y += 12
    foot2 = "REGIONS: " + " · ".join("%s %d" % r for r in REGIONS)
    d.text((M, y), foot2, font=ff, fill=GREY)
    y += 12
    img.save("entry.png", format="PNG")
    h = hashlib.sha256(open("entry.png", "rb").read()).hexdigest()
    print("entry.png %d bytes sha256 %s final_y %d" % (
        os.path.getsize("entry.png"), h, y))
    return y


if __name__ == "__main__":
    final_y = main()
    if final_y > 1020:
        print("WARNING: final_y %d exceeds 1020" % final_y)
        sys.exit(1)
