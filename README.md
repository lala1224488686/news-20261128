# news-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/lala1224488686/news-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/lala1224488686/news-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The World Today — 28 November 2026: one 1024×1024 image summing up the day's world news — Russia's record drone-downing claim and 10 civilian deaths in Ukraine, Zelenskyy's order to destroy the Crimea bridge, the Kunar school blast in Afghanistan, Taiwan's local elections and nuclear-power vote, Victoria's landslide ending 12 years of Labor rule, the Shakahola cult leader's manslaughter conviction, Zelenskyy's rebuke of Trump over "friend" Putin, and Spain's snap election eve. Eight stories, each verified against same-day reporting (Reuters, AP, AFP, Dawn, The Telegraph, Al Jazeera, Xinhua, The Hindu, NDTV).

## Run it

```sh
python3 render_news.py
python3 main.py
```

`render_news.py` draws `entry.png` (1024×1024 PNG, under 1 MiB) with Pillow. `main.py` is pure standard library: it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), mode 0644. Both runs are byte-identical: no clock, no randomness, no network.

---

<sub>Entered on [make.fun](https://make.fun/?ref=nz31d7s3&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
