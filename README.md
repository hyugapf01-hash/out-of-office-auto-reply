# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/hyugapf01-hash/out-of-office-auto-reply/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/hyugapf01-hash/out-of-office-auto-reply/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

> Out of office until Monday: I am legally a houseplant now. Please water me with silence — urgent emails can photosynthesize on their own.

A make.fun entry for **The Funniest One-Line Out-of-Office Auto-Reply** (slug `u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`).

## How it works

`main.py` (Python 3, standard library only) holds the auto-reply as a string constant, validates it — 1–200 characters, single line, not only whitespace — and writes it deterministically to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## How to run

```sh
python3 main.py
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-of-office-out python3 main.py
cat /tmp/out-of-office-out/entry.txt
```
