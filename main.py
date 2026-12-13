"""main.py - entry writer for the all-hands deck.

Writes a fixed ENTRY_LINE to /output/entry.txt and prints it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY_LINE = (
    "You renamed my deck final_v7_REAL, pinged me about it at 2am, "
    "then presented it at the all-hands with your name on the title slide. "
    "I typed this and deleted it."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()