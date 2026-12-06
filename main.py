#!/usr/bin/env python3
"""One-sentence Moon restaurant review (make.fun bounty).

Writes exactly one sentence (1-240 chars) to /output/entry.txt.
Python 3 stdlib only.
"""

import os

ENTRY = (
    # 180 chars, one sentence: verdict + complaint + bill + recommendation,
    # twist ("bread rolls") lands at the end.
    "Three stars: the crater view is flawless, my steak floated off the "
    "plate twice, and the bill lists oxygen as a side dish, but I would "
    "still fly 384,400 km back for the bread rolls."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
