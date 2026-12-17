#!/usr/bin/env python3
"""cron-confessions-dec17-entry

Writes the one-liner excuse to /output/entry.txt. Exit 0 always.
"""

import os

LINE = "I read '*' as 'always.' 43,200 check-ins, one reply: 'stop.'"

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except OSError:
        pass

    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception:
        raise SystemExit(0)
