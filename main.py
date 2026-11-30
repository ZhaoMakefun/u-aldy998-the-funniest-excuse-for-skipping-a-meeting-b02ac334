#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

One original line: a deadpan excuse with a small true detail -- the cat
unplugging the router and then squatting on it like it pays rent. The
joke escalates in three beats (unplugged, sat on it, charging rent)
and stays in the voice of someone actually typing it to their team.
Pure Python standard library, no network, deterministic.
"""

import os

LINE = (
    "Sorry I missed the standup -- my cat unplugged the router, sat on "
    "it, and is now charging me rent for the warm spot."
)

MAX_CHARS = 140


def main():
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert line.strip() == line, "entry must not be padded with whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) >= 1, "entry must be at least one character"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"Wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
