"""One Packet, One Genius Upgrade — make.fun entry.

Reads the one-line entry (entry.txt) sitting next to this script and
writes it verbatim to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: same bytes every run.
"""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.txt"


def main() -> None:
    source = Path(__file__).resolve().parent / ENTRY_FILENAME
    text = source.read_text(encoding="utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_FILENAME).write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
