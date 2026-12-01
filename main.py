"""Copy the shipped excuse line to the grader output directory.

Reads entry.txt from this repository's root and writes it byte-identical
to the output path the house harness expects: $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, otherwise /output/entry.txt.

Python 3.13 standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 180
MIN_ENTRY_LENGTH = 1


def validate_entry(text: str) -> str | None:
    """Return an error message if text fails the house gate, else None."""
    if not (MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH):
        return (
            f"entry.txt must be {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        return "entry.txt must not be only whitespace"
    return None


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("entry.txt not found next to main.py", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
