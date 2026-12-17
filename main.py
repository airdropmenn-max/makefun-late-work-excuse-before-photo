#!/usr/bin/env python3
"""Write one late-to-work excuse line to the make.fun output directory."""
import os
from pathlib import Path

EXCUSE = "At 8:10, my barber finished one side, lost power, and wouldn't let me leave looking like a before photo."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
