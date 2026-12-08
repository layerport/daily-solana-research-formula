"""Daily Solana Research Formula -- make.fun bounty entry.

Writes the workflow formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 stdlib only. Deterministic: no network, no clock,
no randomness, no environment reads beyond the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "DAILY SOL RESEARCH 07:00 UTC: 1) Helius webhooks + Birdeye API "
    "pull SOL price, volume, new pairs; DexScreener checks pair "
    "liquidity; Dune queries TVL/flows; LunarCrush scores X/Telegram "
    "sentiment. 2) GPT-4o scores each token 0-100 on momentum, "
    "liquidity, sentiment. 3) Alert if volume >2x 7d median, price "
    "±8% in 24h, or new-pair liquidity >$50k; ignore pairs <$50k. "
    "4) Telegram routes HIGH to #alerts instantly, LOW to 18:00 UTC "
    "digest; dedup token+signal 6h, max 3/day/token. 5) Postgres "
    "caches; retry 3x backoff, 10 req/s, $5/day cap; missing data "
    "logs to Sentry and skips — never fakes a signal."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ENTRY, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
