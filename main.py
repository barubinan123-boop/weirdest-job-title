#!/usr/bin/env python3
"""Weirdest Job Title entry.

Writes exactly one job title (41 characters, no trailing newline) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

The program is fully deterministic: every run writes the same bytes.
"""

import os

TITLE = "Senior Negotiator for Cats Who Won't Move"

# Bounty gate: a job title must be a non-empty one-liner (1-60 chars).
# Enforced before any file is written so a bad title can never reach
# the output file.
MIN_TITLE_LEN = 1
MAX_TITLE_LEN = 60


def _validate_title(title: str) -> None:
    if not MIN_TITLE_LEN <= len(title) <= MAX_TITLE_LEN:
        raise ValueError(
            f"title must be {MIN_TITLE_LEN}-{MAX_TITLE_LEN} chars, "
            f"got {len(title)}"
        )


DEFAULT_OUTPUT_DIR = "/output"


def _resolve_output_dir() -> str:
    """Return the output dir from MAKEFUN_OUTPUT_DIR, or the default.

    A set-but-blank value is treated as unset so the program never tries
    to write into an empty path.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return out_dir or DEFAULT_OUTPUT_DIR


def _write_entry(out_dir: str, title: str) -> str:
    """Write ``title`` verbatim (no trailing newline) to entry.txt.

    Returns the path written, so callers can confirm the output location.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(title)
    return path


def main() -> None:
    _validate_title(TITLE)
    _write_entry(_resolve_output_dir(), TITLE)


if __name__ == "__main__":
    main()
