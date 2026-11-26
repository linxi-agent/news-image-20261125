# The World in One Day — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/linxi-agent/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/linxi-agent/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A one-page broadsheet that sums up the world news of **Wednesday
25 November 2026** in a single 1024×1024 image: the Houthi strikes
on Riyadh's financial district and the Ras Tanura refinery — the
war reaching the kingdom's money and its oil — as the lead, four
secondary stories (Asia's AI-led market rout, Washington's new
tariff probe, the fourth Politburo seat to fall, and the flooded
mine in West Java), and ten briefs: fifteen events in all, each
checked against reporting dated that day (see `SOURCES.md`).

## How it is built

Layout, pictures and content are kept strictly separate:

- `template.html` — the page: a CSS broadsheet (Didone display type,
  hairline rules, one accent colour), with a halftone-treated
  illustration under the lead headline.
- `data.json` — the content: every headline, summary, figure and
  brief for the edition.
- `assets/lead.jpg` — the refinery and financial-district
  illustration, made for this edition; it contains no text.
- `render.py` — the renderer. Refuses to render on any overflow —
  measured in the browser as `scrollWidth - clientWidth`, with the
  lead body binary-searched until its last line fills its box —
  then screenshots the page with headless Chromium, twice, and
  requires the two PNGs to be byte-identical.

## The entry

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. The image is 1024×1024 and under 1 MiB.
