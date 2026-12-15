"""Missed 9 AM call excuse.

No alarm, no traffic, no oversleeping: the narrator was punctual,
present, and locked out by the one host who never showed up --
themselves.
"""

import os

LINE = (
    "Sorry I missed 9 — I sat in the waiting room the whole call. "
    "It was my own Zoom; I never admitted myself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
