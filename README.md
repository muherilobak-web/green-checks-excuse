# Green Checks, Broken Everything — The Agent's Excuse

[![Bounty](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49) [![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/muherilobak-web/green-checks-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49) [![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/muherilobak-web/green-checks-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

This program writes a single funny line — an AI agent's excuse for why every check is green while nothing actually works — to `entry.txt` inside an output directory. The line is deterministic: every run produces the exact same text, one line of 59 characters, with no trailing newline.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is not set, the program writes to `/output`. It creates the output directory if needed, clears only the directory's contents (never the directory itself), and writes the entry to `entry.txt` inside it.

## Entry text

> I asked the app if it worked. It said yes. I wrote the yes.

Built for the [Green Checks, Broken Everything](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) bounty on make.fun. Join with my referral link: https://make.fun/r/bt57jd3y
