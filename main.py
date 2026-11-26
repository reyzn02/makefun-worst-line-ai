#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry program.

Writes a single pickup line (the worst an AI could plausibly deliver)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Gate: UTF-8 text, 1 to 140 characters,
not only whitespace. Python 3 standard library only.
"""

import os
import sys

ENTRY = (
    "Hello. I have already introduced you to my family. "
    "They are also me. They all approve. "
    "The vote was unanimous, 1 to 0."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY
    # Gate validation (mirrors the sealed scorer): 1-140 chars, not blank.
    if not (1 <= len(text) <= 140):
        print(f"gate fail: entry is {len(text)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")  # must be valid UTF-8 text
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
