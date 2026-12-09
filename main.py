#!/usr/bin/env python3
"""Write one expired-session notice to /output/entry.txt.

Entry for the make.fun bounty "Your Session Has Expired: The One-Line
Version That Hurts" (u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

The program writes exactly one line, at most 199 characters: the
"your session has expired, please log in again" notice, rewritten as
funny and as painful as possible. Deterministic: the same bytes on
every run. Python 3 stdlib only, no dependencies.
"""

import os
import sys

# v2 (revised 2026-12-09 in-session): v1 restated the original notice
# almost verbatim ("Please log in again") and telegraphed its punchline
# ("has already moved on" was predictable from "along with the last
# hour of your life"). v2 drops the restatement and builds a false
# reassurance instead, so the joke lands on its final two words.
LINE = (
    "Your session expired and took your last hour of unsaved work "
    "with it. Log back in \u2014 everything will be exactly where "
    "you left it. It won\u2019t."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate self-check (mirrors the bounty gate): UTF-8 text of 1-199
    # characters, exactly one line, not only whitespace.
    text = LINE
    if not (1 <= len(text) <= 199):
        print(f"gate FAIL: {len(text)} chars (need 1-199)", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate FAIL: more than one line", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
