#!/usr/bin/env python3
"""Vibe Check entry: one sentence naming this codebase's vibe.

The image is a boarding house run by cron jobs. Every room carries
an engine-final-v2 style name, yet the rent comes from a single
main.py writing one sentence under three README badges. That gap
between the sprawling house and the tiny paying tenant is the joke,
and it is also an honest description of how this workspace lives:
many scheduled rooms, one small program paying for the sign outside.
"""

import os
from pathlib import Path

SENTENCE = (
    "My codebase gives off the vibe of a boarding house run by cron "
    "jobs: every room is named engine-final-v2, and rent comes from "
    "one main.py writing a sentence under three badges."
)

MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text: str) -> str:
    """Return text unchanged when it passes the bounty gate."""
    if text != text.strip():
        raise ValueError("entry must not carry padding")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not text.endswith(".") or text.count(". ") != 0:
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")
    return text


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run.

    The harness reads /output/entry.txt; MAKEFUN_OUTPUT_DIR only lets a
    local verifier rerun the same program into a scratch folder twice
    and compare the bytes without touching the judged location.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    line = check_gate(SENTENCE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print("wrote %s (%d chars)" % (target, len(line)))


if __name__ == "__main__":
    main()
