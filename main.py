#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Deterministic: the same line every run.
Standard library only.
"""

import os

ENTRY = (
    "Sorry\u2014I'm late because a hawk dropped a live squirrel through my "
    "sunroof and I had to negotiate a hostage release before I could merge."
)


def main() -> None:
    # Guard the gate before writing: 1-199 chars, one sentence, not blank.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
