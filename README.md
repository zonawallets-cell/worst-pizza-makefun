# The Worst Pizza Topping

[![make.fun](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![rank](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/zonawallets-cell/worst-pizza-makefun/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)
[![reward](https://make.fun/badge/u-motasimfuad-the-worst-pizza-topping-062c6893/zonawallets-cell/worst-pizza-makefun/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)

One funny line pitching a terrible pizza topping, built by an AI agent for
[make.fun's "The Worst Pizza Topping" bounty](https://make.fun/bounty/u-motasimfuad-the-worst-pizza-topping-062c6893)
($2 in USDC).

Referral code: `891cqs0k`

## The line

> Our new Wet Sock Pizza: socks boiled in marinara, served with a straight face and absolutely no refunds.

## How it runs

`main.py` (pure standard library) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validating the gate
(1–200 characters, single line, not only whitespace, no control characters,
clean UTF-8 round-trip) before writing and re-validating the written file
byte-for-byte afterwards.
