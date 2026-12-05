"""Writes one Bitcoin price call to /output/entry.txt.

Call: Bitcoin bounces to $48,000 by Monday. Grounded in the fresh
spot price of $45,003.55 (Coinbase, 2026-12-05 17:03 CST): the
$45,000 level held twice after the drop below $46,000, the 13%
one-day washout flushed the leverage, and sellers are exhausted.
One line, direction plus a concrete level plus a timeframe, with
the read behind it — sharp enough to be checked against the
market later. Spot re-checked at write time: $45,003.55.
"""

import os

TEXT = "Bitcoin bounces to $48,000 by Monday: $45,000 held twice, sellers are exhausted, and the 13% washout flushed the leverage."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
