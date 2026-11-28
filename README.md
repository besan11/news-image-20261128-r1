# news-image-20261128-r1

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/besan11/news-image-20261128-r1/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/besan11/news-image-20261128-r1/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One-page newspaper image summing up Saturday 28 November 2026: 35 stories
(13 drawn + 22 ALSO), the live-consensus trio (Kunar school blast,
Taiwan votes, Victoria), a dated DATE CHECK, a UTC timeline, a map with
numbered pins, status pills with a HOW SURE legend, and a region bar.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jpgk45b3&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>

## Build

```bash
python3 render.py   # writes entry.png (1024x1024, deterministic)
python3 check.py    # local verification, 0 failed
node main.ts        # copies entry.png to $MAKEFUN_OUTPUT_DIR, verifies PNG
```

## Files

- `render.py` — the renderer (Pillow, Liberation fonts in `fonts/`).
- `data.py` — all 35 stories, ALSO list, DATE CHECK, UTC beats, regions.
- `check.py` — local checks (counts, regions, DATE CHECK, pins, PNG).
- `main.ts` — entry point; copies entry.png to the output dir and verifies it.
- `NOTES.md` — sources and dating discipline for every story.
- `fonts/` — Liberation Serif/Sans .ttf (SIL Open Font License).

## Method

Every story was first reported on Saturday 28 November 2026 (verified
live against OneTurn's day page plus BBC, Reuters, AP, Guardian, Al
Jazeera, Taiwan CEC, France 24, and others — see NOTES.md). One side's
word is labelled CLAIM; a confirmed strike is OFFICIAL; a forecast is
FORECAST. Numbers that a vision reader can merge with neighbouring text
are spelled out in words ("18 TO 3", "ABOUT 20", "KMT 11 · DPP 10") and
every big number sits on its own line with its label below it. Stories
from other days (the Pacific Archer disabling, Germany's budget vote,
the Nvidia halt, Canada's Bill 21 ruling, the Reagan wingtip clip)
are named in the red DATE CHECK as left out, never presented as 28 Nov
news.
