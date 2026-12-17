#!/usr/bin/env python3
"""Write the one-line smart-fridge group-chat entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The entry is validated as one non-blank UTF-8 line, at most 180 characters.
"""

import sys
from pathlib import Path

ENTRY = (
    "2 AM, fourth opening: he ate cheese by the handful, then stared "
    "again \u2014 refreshing me won't load better snacks."
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 180:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 180")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "2 AM" not in ENTRY or "fourth" not in ENTRY:
        raise ValueError("entry must carry the 2 AM fourth-opening premise")
    # Method: keep the judged text exactly as written -- reject tabs,
    # double spaces, and a missing final stop so a reformat can never
    # silently change the one-line entry that gets written out.
    if "\t" in ENTRY or "  " in ENTRY:
        raise ValueError("entry must use single spaces only")
    if not ENTRY.endswith((".", "!", "?")):
        raise ValueError("entry must end with terminal punctuation")
    assert 1 <= len(ENTRY) <= 180, (
        f"entry must be 1-180 characters, got {len(ENTRY)}"
    )
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
