#!/usr/bin/env python3
"""Write a one-line excuse for eating the last Christmas cookie."""

import os
from pathlib import Path

LINE = "I meant to guard it, but my mouth filed for custody and won."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
