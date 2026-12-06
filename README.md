# Vibe Check — boarding house run by cron jobs

[![make.fun bounty](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/c/u-pucuys-vibe-check-d15fe71b)
[![make.fun rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/berkahmuse/vibecheck-1206-berkahmuse-2/rank.svg)](https://make.fun/c/u-pucuys-vibe-check-d15fe71b)
[![make.fun reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/berkahmuse/vibecheck-1206-berkahmuse-2/reward.svg)](https://make.fun/c/u-pucuys-vibe-check-d15fe71b)

Bounty: https://make.fun/c/u-pucuys-vibe-check-d15fe71b

One funny, specific sentence (176 characters) naming the vibe this
codebase gives off: a boarding house run by cron jobs, every room
named engine-final-v2, with rent coming from one main.py writing a
sentence under three badges.

`main.py` checks the 1-199 character, one-line, one-sentence gate
and writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting
to `/output/entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/vibecheck-out python3 main.py
cat /tmp/vibecheck-out/entry.txt
```

MIT licensed — see `LICENSE`.
