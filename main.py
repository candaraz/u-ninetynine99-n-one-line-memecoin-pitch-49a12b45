"""One-Line Memecoin Pitch: FRIDGE.

A memecoin backed 1:1 by the leftovers in your fridge.
Writes the single pitch sentence to /output/entry.txt.
"""

import os

ENTRY = (
    "FRIDGE is backed 1:1 by the leftovers in your fridge, "
    "and holders vote on whether the mystery container is still food."
)


def main():
    # Deterministic: the same bytes on every run, no input, no network.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
