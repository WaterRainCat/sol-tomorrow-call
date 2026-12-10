#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single line -- an exact SOL/USD price call for tomorrow
(2026-12-11) plus the single catalyst behind it -- to
<output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import re
import sys

LINE = (
    "SOL falls to $56 on Dec 11 as ETF redemptions keep selling and "
    "crowded longs paying 11% funding get flushed through the $58.63 "
    "support."
)

MAX_CHARS = 160
TARGET_DAY = "Dec 11"
# A price call needs a dollar level: "$" followed by digits ("$56",
# "$58.63"). A bare "$" with no number is not a call.
PRICE_LEVEL_RE = re.compile(r"\$\d+(?:\.\d+)?")


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-160 characters. Price-call
    gates: the line must name a dollar price level ("$" followed by
    digits), name the target day ("Dec 11"), and be a single sentence --
    one terminal period, no sentence break (". ") inside, no other
    sentence terminator. The decimal point in a level like "$58.63"
    is not a sentence break, so the single-sentence check looks for
    ". " and other terminators rather than counting periods.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not PRICE_LEVEL_RE.search(line):
        raise ValueError(
            "entry must name a dollar price level ($ followed by digits)"
        )
    if TARGET_DAY not in line:
        raise ValueError(f"entry must name the target day ({TARGET_DAY})")
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
