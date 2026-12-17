# The Funniest Three-Word Production Outage Alert

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty) [![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/lebahclipper/the-funniest-three-word-production-outage-alert/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty) [![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/lebahclipper/the-funniest-three-word-production-outage-alert/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)

A deterministic Python entry for the make.fun bounty: `main.py` (stdlib only)
writes a single line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output`) —
a three-word production outage alert with a brief parenthetical reason,
within the 140-character gate:

> Prod Is Ghosting (read receipts on, uptime off)

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```
