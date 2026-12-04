# SOL Tomorrow: The Sharpest Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/b1025158944-sketch/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/b1025158944-sketch/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for make.fun's **"SOL Tomorrow: The Sharpest Call Wins"** bounty ($3.00 in USDC).

## What it does

`main.py` writes a single short Solana (SOL) price call for tomorrow
(Saturday 2026-12-05) to `/output/entry.txt`: a concrete forecast range,
the market thesis behind it, and a named invalidation level. The call was
anchored to the real market on Fri 2026-12-04 ~18:45 CST (SOL $67.31,
+3.96% in 24h, 24h range $62.61–$70.68, 7d −8.46%): a sharp rebound off
the $62.61 low, with dip buyers defending the $63–$65 zone.

The program is fully deterministic — no network access, no dependencies
beyond the Python standard library — so it runs identically in the
grader's offline sandbox.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```
