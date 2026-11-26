# The World in One Day — 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/wayanbudi2024-glitch/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/wayanbudi2024-glitch/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

An entry for the [make.fun](https://make.fun) bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126): one
1024×1024 image that sums up the world's news of Thursday 26 November 2026.

The image is a newspaper front page, "The World in One Day", carrying the
day's five biggest stories across five regions:

1. **Trade** — the U.S. proposes new tariffs on 14 economies over "excess capacity".
2. **Egypt** — 31 killed in a fuel tanker fire on Cairo's Ring Road.
3. **North Korea** — Kim Jong Un warns challenging its nuclear status "means war".
4. **New York** — a nor'easter postpones the Macy's Thanksgiving Day Parade for the first time in 100 years.
5. **The Gulf** — oil climbs as Houthis claim a hit on Saudi's Ras Tanura refinery and Iran says tankers struck mines in Hormuz.

## How it works

`main.py` (Python 3 standard library only) copies the shipped `entry.png`
byte for byte to `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`), so both
grading runs write identical bytes:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
