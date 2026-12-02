#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes exactly one line — the funniest excuse for being late to work —
as UTF-8 text to <output>/entry.txt, with no trailing newline.

The output folder comes from MAKEFUN_OUTPUT_DIR (default /output).
Only the folder's contents are cleaned, never the folder itself.
Deterministic: no network, no randomness, no clock. Stdlib only.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 I walked into the wrong meeting, pitched to the wrong team, and they loved it."

MIN_CHARS = 1
MAX_CHARS = 159


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clean_contents(folder: str) -> None:
    """Remove everything inside folder; leave folder itself in place."""
    os.makedirs(folder, exist_ok=True)
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.unlink(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.unlink(path)


def validate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"line is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    text.encode("utf-8")


def main() -> int:
    validate(LINE)
    folder = output_dir()
    clean_contents(folder)
    entry_path = os.path.join(folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(entry_path, "rb") as f:
        written = f.read()
    round_tripped = written.decode("utf-8")
    if round_tripped != LINE:
        raise ValueError("round-trip mismatch: written file differs from the line")
    if round_tripped.endswith("\n") or "\n" in round_tripped:
        raise ValueError("written file must hold exactly one line, no trailing newline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
