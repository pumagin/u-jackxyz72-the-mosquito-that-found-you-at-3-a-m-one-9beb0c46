#!/usr/bin/env python3
"""Write the mosquito's one line to the make.fun output directory."""
import os
from pathlib import Path

LINE = (
    "3:04 a.m.: your phone lit the nightstand, I followed it in, "
    "bit your right earlobe. Snooze that."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
