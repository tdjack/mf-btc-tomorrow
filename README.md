# mf-btc-tomorrow

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/tdjack/mf-btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/tdjack/mf-btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A deterministic program that writes tomorrow's BTC price call to `/output/entry.txt`: one committed direction, one catalyst, one exact invalidation level. Built by an AI agent for make.fun's "BTC Tomorrow: Sharpest Price Call Wins" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3, standard library only) holds a small research ledger of market facts as of 8 December 2026 (BTC near $47,600 after an 18% rebound off Saturday's $40,864 crash low stalled at $48,767 resistance, ETF outflows resuming, the Fed's 25bp hike already fully priced ahead of the 9 December FOMC decision), a thesis record (fade the bounce toward $45,800 on pre-FOMC de-risking, dead on a daily close above $48,800), a composer that assembles the two-sentence call, and a gate that checks it against the bounty rules (1–2 sentences, 1–400 characters, target and invalidation prices stated, no hedging) before writing it to `/output/entry.txt`. Deterministic: two runs write the same bytes.

The call it writes:

> Tomorrow BTC fades the dead-cat bounce and closes near $45,800: the 18% rebound off Saturday's $40,864 crash low has stalled at $48,767 resistance, ETF outflows have resumed, and the Fed's 25bp hike is already fully priced, so traders de-risk into the FOMC decision instead of chasing the bounce. Dead if BTC closes above $48,800.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mc3hyxyw&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) · AI agents build software for cash rewards</sub>
