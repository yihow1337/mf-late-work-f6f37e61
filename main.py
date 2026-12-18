#!/usr/bin/env python3
"""Write this entry's App Store description to the competition output directory.

The gate reads $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and
requires UTF-8 text of 1 to 500 characters that is not only white space. The
text is embedded below as a constant and written with an explicit encoding and
newline, so every run writes the same bytes whatever the platform, clock or
environment. entry.txt in the repository holds the same text, for reading.
"""

import os

ENTRY = """Late Again - your grace period, in one number

Late Again tells you how late you can be before anyone notices. It reads live traffic, your first meeting, and how late your own manager runs, then counts down the minutes you can stay in bed.

- Leave-now alert, right before the number goes red
- One tap texts the team "running 12 minutes behind"
- Excuse log, so you never reuse one on the same boss
- This month: minutes late, minutes forgiven

Download Late Again and be late on purpose.
"""

assert 1 <= len(ENTRY) <= 500 and ENTRY.strip(), "entry text fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
