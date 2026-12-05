#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The line is fixed text, so every run writes the
same bytes. No randomness, no network, no clock, stdlib only.
"""

import os
import sys

LINE = "Bitcoin tops $250,000 before 2027 ends, the day AI agents first settle more on-chain value than all human traders combined."

MAX_CHARS = 180


def validate_line(line: str) -> None:
    """Guard the competition gate: 1-180 chars, exactly one line."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be exactly one line, no leading/trailing space")


def resolve_output_dir() -> str:
    """Output dir from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(line: str, out_dir: str) -> str:
    """Write the line straight to entry.txt; return the path written.

    Plain write, no temp file, no rename, nothing removed, and the output
    directory itself is never touched. Reads the file back and refuses to
    report success unless the bytes on disk are exactly the line.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(target, "rb") as f:
        if f.read().decode("utf-8") != line:
            raise OSError(f"entry.txt mismatch after write: {target}")
    return target


def main() -> int:
    try:
        validate_line(LINE)
    except ValueError as exc:
        print(f"error: invalid entry line: {exc}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    try:
        write_entry(LINE, out_dir)
    except OSError as exc:
        print(f"error: cannot write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
