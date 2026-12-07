#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes the forecast entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default "output"). Stdlib only, fully deterministic.
"""

# Entry is a single fixed string: no randomness, no network, no time input.

import os

ENTRY = (
    "Bitcoin trades $46,900 on 7 Dec after a 32% flush: $59,627 on 1 Dec "
    "to a $40,811 low on 5 Dec, then a $46,391 close on 6 Dec (+7.8%) as "
    "buyers met the low. The driver is institutional selling: US spot ETFs "
    "lost $1.38B in December's first four sessions, including a $715.6M "
    "outflow on 3 Dec and $535.7M on 4 Dec, after a record $6.2B November. "
    "But the selling is priced in: 5 Dec printed the slide's heaviest "
    "volume (63,000 BTC) and spot now coils between $43,000 support and "
    "$47,465 resistance. With flows still negative, expect a grind, not a "
    "V: a slow reclaim toward the 50% retracement near $50,200. Call: BTC "
    "$51,000 on Christmas Day 2026, range $45,000-$56,000, confidence 55%. "
    "Wrong if a daily close breaks $43,000 - then $40,000 retests; a close "
    "above $50,730 pulls the call to $56,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
