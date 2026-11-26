#!/usr/bin/env python3
"""Write the 26 November 2026 news front page to the output directory.

The entry image ships in this repository as entry.png; this program copies
it byte for byte to $MAKEFUN_OUTPUT_DIR (or /output when unset), so every
run writes exactly the same bytes.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Copy the bytes unchanged: the output must be identical on every run.
    data = source.read_bytes()
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
