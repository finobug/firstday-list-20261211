"""First Day Advice entry: one line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "On day one, write down everything you do not know before answering "
    "anything: that list is the only memory you get to keep."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
