#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes a compact, repeatable formula for AI Shorts to /output/entry.txt:
the hook template for the first two seconds, the caption system, the
retention beat map and the tool chain, applied beat by beat to the
example Short "I Let My AI Farm a Testnet While I Slept".
Pure Python standard library, deterministic: the same text every run.
"""

import os
import sys

LINE = (
    "0-2s: alarm 06:00, balance up, VO 'My AI farmed a testnet while I "
    "slept.' Caps: word-by-word, bold white, yellow $/nums, low-center. "
    "0-5 alarm+balance; 5-12 02:00/03:30/05:00 1 line each; 12-20 failure; "
    "20-27 balance; 27-30 'Tomorrow: sold?' CapCut 1.05x VO. "
    "Same alarm daily."
)

MAX_CHARS = 1_200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str | None:
    """Return an error message when the text breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"text is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "text must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "text must be a single line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
