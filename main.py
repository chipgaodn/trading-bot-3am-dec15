"""Funniest 3 AM trading bot status line — one-line entry.

Writes a single overnight status ping (under 140 characters, per the
bounty spec) to /output/entry.txt. Deterministic: same line every run.
"""

import os

LINE = "3AM status: panic-sold the dip, bought it back 40 seconds later at a premium, and logged it as 'conviction.' Sleep well."


def main():
    assert 1 <= len(LINE) < 140, f"line must be under 140 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
