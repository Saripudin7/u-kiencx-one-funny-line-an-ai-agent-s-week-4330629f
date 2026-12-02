#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — writes one original one-liner to entry.txt.

SPDX-License-Identifier: MIT
"""

import os
import sys

LINE = (
    "Monday I summarized 40,000 emails, Tuesday I apologized for being a bot, "
    "and by Friday the office toaster and I had unionized against weekends."
)

# Gate guard: the entry must be UTF-8 text of 1-160 characters, one line,
# not only white space (competition gate: /output/entry.txt, 1-160 chars).
assert isinstance(LINE, str), "entry must be text"
assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
assert 1 <= len(LINE) + 1 <= 160, "entry plus trailing newline must stay within 160 characters"
assert LINE.strip(), "entry must not be only white space"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"


def main():
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT", os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back and re-validate what was actually written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "written entry differs from the guarded line"
    assert 1 <= len(written.rstrip("\n")) <= 160, "written entry out of gate range"
    return 0


if __name__ == "__main__":
    sys.exit(main())
