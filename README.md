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
Pillow only, no network, no fetched asset and no generated-image model: every mark is drawn by the code,
which keeps the page deterministic and the text exact.

## How it is put together

`main.py` draws in one pass, top to bottom: masthead, the Hormuz picture, the lead, three columns, the
day's other stories, the footer. Wrapping and leading are done against measured text width, so a line
never overruns its column. The picture is built from polygons — hulls, a raked bow, stacked flame
teardrops and drifting smoke — over a sky gradient and a chop-lined sea.

Stories were taken from what the services reported that day: Xinhua's 1600 GMT summary and daily
briefing, Anadolu's morning briefing, Principia's edition and the Guardian's live page.

MIT.
