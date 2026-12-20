# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/hyugapf01-hash/out-of-office-auto-reply/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![Reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/hyugapf01-hash/out-of-office-auto-reply/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

> Out of office until Monday: I am legally a houseplant now. Please water me with silence — urgent emails can photosynthesize on their own.

Entry for the make.fun bounty **The Funniest One-Line Out-of-Office Auto-Reply** (`u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`).

## How it works

`main.py` is a dependency-free Python 3 script. It keeps the auto-reply in one constant, checks that it is a single non-blank line of 1–200 characters, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads the file back to confirm the contents match exactly — no trailing newline, same bytes on every run.

## Run it

```sh
python3 main.py
```

To choose where `entry.txt` lands:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ooo-out python3 main.py
cat /tmp/ooo-out/entry.txt
```
