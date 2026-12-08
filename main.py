"""GYMJAN — One-Line Memecoin Pitch entry.

The program writes a single invented memecoin pitch to /output/entry.txt.
"""

import os

PITCH = (
    "GYMJAN is backed by every New Year's resolution, "
    "and the whitepaper is a gym membership that expires on January 15th."
)


def main():
    # Gate: entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(PITCH) <= 160, "pitch outside the 1-160 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
