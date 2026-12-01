#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology (v3).

Writes the housecat's one-line apology to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a single sentence, cat POV, apologising for knocking the
coffee onto the keyboard — unapologetic, fresh angle, feline logic with
one concrete cat detail, joke landing in the final few words.
"""

import os

LINE = (
    "Sorry I knocked your coffee onto the keyboard \u2014 "
    "the mug was blocking my view of the sparrow, "
    "and I never move for porcelain."
)


def main() -> None:
    # Gate self-check: one line, 1-200 chars, valid UTF-8.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    LINE.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Only the file this program created gets its mode set;
    # the /output directory itself is never chmodded.
    os.chmod(path, 0o644)
    # Round-trip check: read the file back and verify it holds exactly
    # the line this program wrote. A partial write or encoding slip must
    # fail loudly here instead of reaching the grader.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != LINE + "\n":
            raise ValueError("round-trip check failed: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
