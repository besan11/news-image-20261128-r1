#!/usr/bin/env python3
"""news-image-20261128 r1 — local checks (0 failed required).

Verifies the template checklist that can be checked from data alone:
story count 33-39, region balance (no region > 1/3), DATE CHECK
consistency with the leads, UTC strip, region bar sum, pins, and the
rendered PNG (size, dimensions, determinism is checked by main.ts).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import (ALSO, CUTOFF_UTC, DATE_CHECK, PINS, REGIONS, ROWS, TRIO,
                  UTC_BEATS)

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


drawn = TRIO + ROWS
total = len(drawn) + len(ALSO)
check(33 <= total <= 39, "story total %d in 33-39" % total)
check(len(drawn) == 13, "drawn panels 13 (got %d)" % len(drawn))
check(len(ALSO) == 22, "ALSO rows 22 (got %d)" % len(ALSO))
check([s["n"] for s in drawn] == list(range(1, 14)),
      "drawn numbers 1-13 in order")
check([a[0] for a in ALSO] == list(range(14, 36)),
      "ALSO numbers 14-35 in order")

regions = {}
fields = set()
for s in drawn:
    regions[s["region"]] = regions.get(s["region"], 0) + 1
    fields.add(s["field"])
for _n, _c, _h, _p, reg, fld, _s in ALSO:
    regions[reg] = regions.get(reg, 0) + 1
    fields.add(fld)
check(sum(regions.values()) == total, "region counts sum to %d" % total)
mx = max(regions.values())
check(mx * 3 <= total, "max region %d <= 1/3 of %d" % (mx, total))
check(dict(REGIONS) == regions, "REGIONS bar matches story regions")
check(len(fields) >= 10, "fields %d (>=10): %s" % (len(fields),
      ", ".join(sorted(fields))))

# Every drawn panel carries a number, a label, a pill, a scene, a source.
for s in drawn:
    check(bool(s["number"]) and bool(s["number_label"]),
          "panel %d has number+label" % s["n"])
    check(s["pill"] in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM",
                        "FORECAST"), "panel %d pill %s" % (s["n"], s["pill"]))
    check(bool(s["source"]), "panel %d has a source" % s["n"])
for a in ALSO:
    check(a[3] in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM",
                   "FORECAST"), "ALSO %d pill %s" % (a[0], a[3]))
    check(bool(a[6]), "ALSO %d has a source" % a[0])

# DATE CHECK: 6 items, all dated, none is a lead story.
check(len(DATE_CHECK) == 6, "DATE CHECK has 6 items")
lead_words = set()
for s in TRIO:
    lead_words.update(w.lower() for w in s["headline"].split()
                      if len(w) > 4)
for item in DATE_CHECK:
    check("27 Nov" in item or "26 Nov" in item or "not yet" in item,
          "DATE CHECK dated: %s" % item[:40])
# No lead story may appear in DATE CHECK as another day's story.
for s in TRIO:
    key = s["headline"].split()[0].lower()
    check(not any(key in it.lower() and "28" not in it
                  for it in DATE_CHECK),
          "lead '%s' not contradicted in DATE CHECK" % s["headline"][:30])

check(len(UTC_BEATS) == 7, "UTC strip has 7 beats")
check(all(len(b) == 2 for b in UTC_BEATS), "UTC beats are (time, text)")
check(sorted(PINS) == list(range(1, 14)), "map pins 1-13")
check(bool(CUTOFF_UTC), "wire cutoff written: %s UTC" % CUTOFF_UTC)

png = os.path.join(HERE, "entry.png")
if os.path.exists(png):
    from PIL import Image
    im = Image.open(png)
    check(im.size == (1024, 1024), "entry.png is 1024x1024")
    check(os.path.getsize(png) <= 1048576, "entry.png <= 1 MiB (%d bytes)"
          % os.path.getsize(png))
    check(open(png, "rb").read(8) == b"\x89PNG\r\n\x1a\n",
          "entry.png has PNG magic bytes")
else:
    check(False, "entry.png exists (run render.py first)")

print("---")
if fails:
    print("%d FAILED" % len(fails))
    sys.exit(1)
print("0 failed")
