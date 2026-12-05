#!/usr/bin/env python3
"""Entry program for the Bitcoin Closing Price on 7 December bounty.

Writes one exact Bitcoin price call plus one sentence of reasoning to
/output/entry.txt. Python standard library only: no network, no
randomness, no clock. Two runs write byte-identical output.
"""
import os
import sys
from pathlib import Path

TEXT = (
    "Bitcoin closes 7 December at $44,850. "
    "After the $41,541 capitulation low flushed $3.7B of leverage, "
    "forced selling is spent and BTC holding above $43,000 sets up a "
    "relief close toward the $45,500 resistance."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    data = TEXT.encode("utf-8")
    if not 1 <= len(TEXT) <= 240:
        print(f"entry is {len(TEXT)} chars, outside the 1-240 gate",
              file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_bytes(data)
    written = out.read_bytes()
    if written != data:
        print("output differs from the intended text after write",
              file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} bytes, {len(TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
