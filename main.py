#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes one excuse to /output/entry.txt. Gate: at most 180 characters,
and it has to be sayable to a manager's face.
"""

import os
import sys

# Sayable to a manager because every clause is checkable and none
# of it blames anyone: the 6:40 bus died, the replacement cost 25
# minutes, and the 800-meter sprint is the effort that buys mercy.
# The payoff is deliberately small — only the first slide missed.
MESSAGE = (
    "Sorry I'm late — my 6:40 bus broke down, the replacement took "
    "25 minutes, and I ran the last 800 meters so I'd only miss "
    "the first slide."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 180, f"entry is {len(line)} chars, gate allows 180"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
