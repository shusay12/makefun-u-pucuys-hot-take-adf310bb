#!/usr/bin/env python3
"""Hot Take — u-pucuys-hot-take-adf310bb.

Writes one controversial but true take on AI coding agents, as a single
unhedged sentence, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. No network, no randomness, no
environment secrets: the output is fully deterministic.
"""

import os
import sys

ENTRY = (
    "Every team that lets an AI agent write code it never reads is not "
    "shipping faster, it is just deferring its next outage."
)

MIN_CHARS = 1
MAX_CHARS = 199


def _length_ok(text: str) -> bool:
    """Length within the competition gate (1..199 chars)."""
    return MIN_CHARS <= len(text) <= MAX_CHARS


def _non_blank(text: str) -> bool:
    """Not only whitespace."""
    return bool(text.strip())


def _single_line(text: str) -> bool:
    """No embedded line breaks."""
    return "\n" not in text and "\r" not in text


def gate_ok(text: str) -> bool:
    """The competition gate: UTF-8 text of 1 to 199 characters, not only
    whitespace, a single line."""
    return _length_ok(text) and _non_blank(text) and _single_line(text)


def _gate_failures(text: str) -> list[str]:
    """Names of the gate checks `text` fails (empty when it passes)."""
    failures = []
    if not _length_ok(text):
        failures.append(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if not _non_blank(text):
        failures.append("blank")
    if not _single_line(text):
        failures.append("multi-line")
    return failures


def main() -> int:
    failures = _gate_failures(ENTRY)
    if failures:
        print(f"gate failed: {'; '.join(failures)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write byte-exactly by reading it back.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: written bytes differ from ENTRY",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
