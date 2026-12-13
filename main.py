"""Deliver one entry line to /output/entry.txt and print it for confirmation."""

from pathlib import Path

ENTRY_LINE = "You renamed my deck final_v7_REAL, pinged me about it at 2am, then presented it at the all-hands with your name on the title slide. I typed this and deleted it."
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry as UTF-8 text and echo it to standard output."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
