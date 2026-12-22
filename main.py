"""Printer excuse entry: replacement-jealousy, one first-person line.

Concrete petty detail first (11:58, Dana, return label), machine voice
throughout, punchline in the back half (page 1 went missing).
"""

import os

EXCUSE = (
    "I jammed at 11:58 on Dana's return label for my replacement; "
    "the new printer can start by explaining where page 1 went."
)


def main():
    # Sealed gate: UTF-8, 1-160 chars, single line, no surrounding quotes.
    if not 1 <= len(EXCUSE) <= 160 or "\n" in EXCUSE:
        raise SystemExit("entry line out of bounds")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
