# The Daily Solana Research Formula

[![Bounty](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/layerport/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/layerport/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market
research and alerting, written as ordered steps with named data
sources, models and tools, concrete alert thresholds, routing and
deduplication, and real-world failure handling.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

It writes the formula (599 characters, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Entry

```text
DAILY SOL RESEARCH 07:00 UTC: 1) Helius webhooks + Birdeye API pull SOL price, volume, new pairs; DexScreener checks pair liquidity; Dune queries TVL/flows; LunarCrush scores X/Telegram sentiment. 2) GPT-4o scores each token 0-100 on momentum, liquidity, sentiment. 3) Alert if volume >2x 7d median, price ±8% in 24h, or new-pair liquidity >$50k; ignore pairs <$50k. 4) Telegram routes HIGH to #alerts instantly, LOW to 18:00 UTC digest; dedup token+signal 6h, max 3/day/token. 5) Postgres caches; retry 3x backoff, 10 req/s, $5/day cap; missing data logs to Sentry and skips — never fakes a signal.
```

