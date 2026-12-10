#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

A small deterministic program that writes one horror story for developers to
/output/entry.txt. The story is a single sentence of 200 characters or fewer,
naming a real dev nightmare and landing the scare: a Friday-night deploy, a
dropped production database, and a backup that turns out to be a screenshot.

Standard library only. No input is read, no network is used, nothing is
printed to stdout beyond a short confirmation line.
"""

import os

ENTRY = (
    "On Friday night I pushed straight to production, dropped the "
    "database by mistake, and discovered the only backup was a "
    "screenshot of the schema from 2019."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.count(".") == 1 and line.endswith("."), "entry must be one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote one sentence ({len(line)} chars) to /output/entry.txt:")
    print(line)


if __name__ == "__main__":
    main()
