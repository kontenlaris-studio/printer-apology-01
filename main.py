"""The Printer Apology — one line from an office printer.

The printer apologizes for eating a 47-page report at page 46,
blaming the cheap paper it was fed. The line is built as one
filmable scene with the punch in the final clause: the cheap paper
becomes a dare, and the printer took it.
"""

import os

LINE = (
    "Sorry I ate your 47-page report at page 46 — the cheap paper "
    "tasted like a dare, and I took it."
)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
