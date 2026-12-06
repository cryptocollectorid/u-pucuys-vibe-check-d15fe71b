#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

Writes a single original line naming the vibe this codebase gives off
to /output/entry.txt (falling back to ./output/entry.txt when /output
is not writable).
"""

import os

# The line: this codebase is a single file whose only job is to describe
# itself — two concrete details (the hardcoded LINE constant, the spare
# ./output fallback), one punch.
LINE = (
    "My whole codebase is one Python file whose only job is describing "
    "itself in a hardcoded string named LINE, and it still keeps a spare "
    "./output folder in case /output says no."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"line is {len(line)} chars, must be 1-199"
    assert line.strip(), "line must not be only whitespace"
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(line)
            print(f"wrote {len(line)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write to /output/entry.txt or ./output/entry.txt")


if __name__ == "__main__":
    main()
