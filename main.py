#!/usr/bin/env python3
"""Write the fridge's 2 AM grumble to entry.txt in the output directory."""

import os
from pathlib import Path

LINE = (
    "2:07, you open me for one pickle, stare 40 seconds, take nothing, "
    "and my light just billed the lettuce for your indecision."
)


def main() -> None:
    raw_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_output_dir or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
