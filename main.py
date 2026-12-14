#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry."""

import os
from pathlib import Path

ENTRY = "My review says I 'need to communicate more' — from the boss who answered my 3-page weekend report with 'k.'"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Exact entry text, deliberately with no trailing newline.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
