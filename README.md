[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/acaiyaya/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/acaiyaya/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day

Thursday 3 December 2026 · 48 stories · 11 regions · 12 drawn scenes

A 1024 × 1024 broadsheet covering the war in Ukraine, Kim Jong-un’s China visit, the UN report on Lebanon and the day’s news and scheduled events. The world map keys 14 locations to numbered stories, and the timeline uses UTC.

![The World in One Day broadsheet](entry.png)

[CONTENT.md](CONTENT.md) gives the full briefs, earlier reporting dates, sources and schedule. The front page uses a single edition date.

## Run it

Use Python 3 with Pillow 10.2.0 and system Liberation and DejaVu fonts to render the PNG. The runner uses Node 22 and the standard library.

```sh
mkdir -p out && python3 draw.py && MAKEFUN_OUTPUT_DIR=out node main.ts
```

The renderer writes `entry.png` in the repo root. The runner copies it to `MAKEFUN_OUTPUT_DIR` and defaults to `/output`.

<sub>Entered on [make.fun](https://make.fun/?ref=5ttpknjz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
