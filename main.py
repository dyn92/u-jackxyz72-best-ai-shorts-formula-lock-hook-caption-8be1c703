#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes a compact, repeatable formula for AI Shorts to /output/entry.txt:
the hook template for the first two seconds, the caption system, the
retention beat map and the tool chain, applied beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept".
Pure Python standard library, deterministic: the same text every run.
"""

import os

LINE = (
    "0-2s: alarm 06:00, balance up, VO 'My AI farmed a testnet while I "
    "slept.' Caps: word-by-word, bold white, yellow $/nums, low-center. "
    "0-5 alarm+balance; 5-12 02:00/03:30/05:00 1 line each; 12-20 failure; "
    "20-27 balance; 27-30 'Tomorrow: sold?' CapCut 1.05x VO. "
    "Same alarm daily."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
