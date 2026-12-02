"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single line, the funniest excuse for being late to work,
to /output/entry.txt.
"""

import os

LINE = "I got stuck behind a hearse for a man I never met, and it felt rude to overtake him."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
