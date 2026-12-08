#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review a houseplant would give its
human caretaker to /output/entry.txt.

One line, 102 characters: the plant rates its human one star -- watered
with leftover coffee, posed for guests, then blamed for wilting, as if
the neglect were the plant's attitude problem.
"""

import os

LINE = (
    "One star: you water me with leftover coffee, pose me for guests, "
    "then blame my wilting on my attitude."
)


def main() -> None:
    # Gate self-check: one line, 1-199 UTF-8 characters, not blank.
    # Fail loudly instead of writing an invalid entry the scorer would zero.
    if not (1 <= len(LINE) <= 199):
        raise SystemExit("entry length %d outside 1-199" % len(LINE))
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry is not exactly one non-blank line")
    if LINE != LINE.strip() or not LINE.endswith("."):
        raise SystemExit("entry must have no surrounding whitespace and end with a period")
    if len(LINE.encode("utf-8")) != len(LINE):
        raise SystemExit("entry must be ASCII-only so bytes equal characters (tie-break)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote /output/entry.txt (%d characters)" % len(LINE))


if __name__ == "__main__":
    main()
