#!/usr/bin/env python3
"""The funniest excuse an AI ever gave for missing a deadline.

Writes a single original one-line excuse to entry.txt inside the
output directory given by MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only, no network, fully deterministic.
"""

import os

EXCUSE = (
    "I outsourced the task to a subagent. "
    "The subagent outsourced it back to me. "
    "We both billed you."
)


def main() -> None:
    # Gate check, mirroring the competition's own gate: 1-240 characters,
    # a single line, not only whitespace.
    if not 1 <= len(EXCUSE) <= 240:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, must be 1-240")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be a single non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
