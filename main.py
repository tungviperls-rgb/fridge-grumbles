#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — make.fun entry v3.

Writes the single winning line (107 characters / 107 bytes, gate 139) to
/output/entry.txt in the harness, falling back to ./output/entry.txt and
finally stdout when /output is not writable.
"""

import os
import sys

LINE = (
    "That's your fourth visit at 2 a.m. and no cake has spawned; "
    "close me, I'm cold storage, not a slot machine."
)
MAX_CHARS = 139


def output_candidates():
    """Yield candidate output paths, harness location first."""
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "output", "entry.txt")


def write_entry(line):
    """Write line to the first writable candidate; return path or None."""
    for path in output_candidates():
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            return path
        except OSError:
            continue
    return None


def main():
    # Collapse any accidental runs of whitespace so the judged line is
    # exactly the single-spaced text that was counted during selection.
    line = " ".join(LINE.split())
    assert "\n" not in line, "entry must be one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate {MAX_CHARS}"
    # Count bytes as well as characters: a multibyte character (e.g. an
    # em dash at 3 bytes) can pass a character gate and fail a byte gate.
    assert len(line.encode("utf-8")) <= MAX_CHARS, (
        f"entry is {len(line.encode('utf-8'))} bytes, gate {MAX_CHARS}"
    )
    path = write_entry(line)
    if path is None:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
