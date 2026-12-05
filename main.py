#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact Bitcoin price call (one line, 1-280 chars) to
$OUTPUT_DIR/entry.txt with no trailing newline.

The call is for the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07 (the day after the entry deadline).
"""

import os
import sys

PRICE = "$44,200"

LINE = (
    "$44,200. Forced selling flushed $3.7B of longs and the $42,000 low held "
    "twice, so shorts cover into the weekend and price drifts back toward "
    "the $45,500 breakdown level."
)


def main() -> int:
    if not LINE or LINE.strip() == "":
        print("entry line must not be blank", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if not LINE.startswith(PRICE + "."):
        print("entry line must open with the single price call", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 280:
        print(f"entry line is {len(LINE)} chars, must be 1-280", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")
    data.decode("utf-8")  # sanity: must be valid UTF-8

    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
