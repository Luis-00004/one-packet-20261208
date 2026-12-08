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
    # Guard: the bounty caps the entry at 180 characters; refuse
    # to emit anything outside the 1..180 range rather than
    # silently writing an invalid entry.
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1..180 chars, got {len(text)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so the output is byte-stable
    # regardless of locale or default encoding.
    with open(out_dir / ENTRY_FILENAME, "wb") as f:
        f.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
