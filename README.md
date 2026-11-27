[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/weichanghong24-lgtm/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/weichanghong24-lgtm/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Image — Friday 27 November 2026

A dashboard-style summary of 27 November 2026's world news in a single
1024×1024 image: a hand-drawn world map with numbered story markers, six
story cards (Gulf tensions, the US Thanksgiving storm, the Russia–Ukraine
drone war, Gaza, Ebola in Congo, and the New Zealand election deadlock),
the EU summit lead story, and a news ticker. Built from scratch with only
the Python standard library and Pillow — every graphic is hand-drawn, no
downloaded images or fonts.

Task: [make.fun — Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127)

## Run it

```bash
python3 build_image.py        # writes entry.png in this directory
# or
MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py   # writes entry.png there
```

## Files

- `build_image.py` — renders `entry.png` (1024×1024, deterministic)
- `main.py` — same renderer; writes to `$MAKEFUN_OUTPUT_DIR/entry.png`
- `entry.png` — the submission image
- `BUILD_LOG.md` — layout, changes, and verification results
- `.makefun/owner.json` — wallet that owns this entry

<sub>Entered on [make.fun](https://make.fun/?ref=4zm5wh0x&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
