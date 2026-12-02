#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program for make.fun.

Writes one line, no more than 140 characters, pitching an original game
idea to a publisher, to <output>/entry.txt. The output directory is
$MAKEFUN_OUTPUT_DIR when set, /output when it exists, and ./output
otherwise. The program takes no arguments, exits 0, and is deterministic:
it writes exactly the same bytes on every run.
"""

import os

PITCH = (
    "UNDERSTUDY: you're the hero's stunt double \u2014 you slay the dragon, "
    "he takes the bow, until the night you decide the glory is yours."
)


def output_dir() -> str:
    """Resolve the directory entry.txt is written to."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main() -> int:
    """Write the pitch line to entry.txt and exit 0."""
    pitch = PITCH.strip()
    if not pitch or len(pitch) > 140 or "\n" in pitch:
        raise SystemExit("pitch must be one line of 1-140 characters")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(pitch)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
