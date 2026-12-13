"""Deliver one entry line to /output/entry.txt and print it for confirmation."""

from pathlib import Path

ENTRY_LINE = "You renamed my deck final_v7_REAL, pinged me about it at 2am, then presented it at the all-hands with your name on the title slide. I typed this and deleted it."
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry line (≤200 UTF-8 chars) to /output/entry.txt and echo it to stdout."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE, encoding="utf-8", newline="\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
