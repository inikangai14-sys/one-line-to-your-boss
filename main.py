#!/usr/bin/env python3
"""Write the one line to the boss that would never be sent."""

import os
from pathlib import Path

LINE = (
    "You CC'd 38 people to ask for the file attached to the email you "
    "were replying to — then marked me down for 'communication.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
