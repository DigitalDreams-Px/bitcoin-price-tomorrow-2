#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning
to /output/entry.txt. Stdlib only; no network, no inputs.
"""
import os

ENTRY = (
    "Bitcoin closes at $45,000 on 7 December 2026 (00:00 UTC). "
    "After the quantum-fear sell-off flushed BTC to its intraday low "
    "on record volume, dip buyers step in at the round-number level "
    "and the oversold bounce carries it back toward the prior day's close."
)


def main():
    # The call is fixed at build time from the live market read on
    # 6 Dec 2026 ~08:40 AEDT: BTC ~$43,800 USD (~A$65,600) after a
    # three-day crash from ~$58,900, with an intraday flush low of
    # $40,833 on record volume. Target is the Binance BTC/USDT daily
    # close at 00:00 UTC on 7 Dec 2026: a bounce back toward the
    # prior day's close, not a new low.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
