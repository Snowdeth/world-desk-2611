# The World Desk — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=world_desk_2611)

[![rank](https://make.fun/badge/news-image-20261126/Snowdeth/world-desk-2611/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=world_desk_2611)

[![reward](https://make.fun/badge/news-image-20261126/Snowdeth/world-desk-2611/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=world_desk_2611)

One front page for Thursday 26 November 2026: two tankers burning in the Strait of Hormuz under the lead,
Houthi missiles over Riyadh and a threatened offensive in Gaza beside it, an EU summit deadlocked on
money for Kyiv, and the day's tariffs, retail collapse and space launch beneath. World, science, business
and tech on one sheet, the date in the masthead.

![the page](screenshots/preview.png)

## Running it

```
python3 main.py
```

Writes `entry.png` beside the script, or `/output/entry.png` when `/output` exists so the grader finds it.
Standard library only: no Pillow, no network, no fetched asset and no generated-image model. Every mark is
drawn by the code, which keeps the page deterministic and the text exact. The grader runs an empty
`python:3.13-slim`, and that is why nothing is imported beyond `zlib`, `struct` and `os`.

## How it is put together

- `raster.py` — an RGB canvas with filled polygons, ellipses and bitmap text, and a PNG writer of its own (filter 0 rows, one IDAT, every checksum)
- `fonts/body.txt` — 8x13 body glyphs, one character per block
- `fonts/head.txt` — 12x26 headline cells, one line per character
- `main.py` — the page: masthead, the Hormuz picture, the lead, three columns, the day's other stories, footer

Wrapping is done against the measured cell width, so a line never overruns its column. The picture is
built from polygons — hulls, a raked bow, stacked flame teardrops and drifting smoke — over a sky
gradient and a chop-lined sea. If `/output` cannot be written the page lands beside the script.

Stories were taken from what the services reported that day: Xinhua's 1600 GMT summary and daily
briefing, Anadolu's morning briefing, Principia's edition and the Guardian's live page.

MIT.
