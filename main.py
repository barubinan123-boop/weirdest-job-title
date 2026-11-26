#!/usr/bin/env python3
"""Weirdest Job Title entry.

Writes exactly one job title (41 characters, no trailing newline) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

The program is fully deterministic: every run writes the same bytes.
"""

import os

TITLE = "Senior Negotiator for Cats Who Won't Move"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TITLE)


if __name__ == "__main__":
    main()
