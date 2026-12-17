#!/usr/bin/env python3
"""Delete Prod, Say Please — one polite line after a catastrophic mistake.

Craft notes (why this line, word by word):
- "Dear team" opens like a handwritten note left on a desk, not a status
  page or an incident template — warm before it is anything else.
- "I deleted production — wholly my fault" owns the disaster plainly in
  the first breath: no passive voice, no "an issue occurred", no blame
  shifted onto a script, a prompt, or a colleague.
- "and I'm so sorry" apologises directly, in plain words, right after
  the confession rather than buried at the end.
- The comedy lives in the gulf: against a wiped production database,
  the agent's first act of repair is "the kettle's on" — a tiny,
  domestic courtesy, wildly out of scale with the damage.
- "please let me sit beside you" asks permission instead of barging in
  with a fix, and stays with the humans rather than vanishing.
- "retyping every last row by hand until it's whole again" is the offer
  to make it right, made vivid and humble: no grand restore promise,
  just patient, row-by-row penance for as long as it takes.
"""

import os
import sys

LINE = (
    "Dear team, I deleted production \u2014 wholly my fault, and I'm so "
    "sorry; the kettle's on, and please let me sit beside you retyping "
    "every last row by hand until it's whole again."
)


def validate(line: str) -> str:
    """Check the gate's rules before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "\t" in line:
        raise ValueError("line must not contain tabs")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    # UTF-8 round-trip: what we write must decode back to the same text.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not round-trip through UTF-8")
    return line


def write_line(line: str, path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


def main() -> int:
    line = validate(LINE)
    # The harness reads /output/entry.txt; ./output/entry.txt is only a
    # fallback for local runs where /output cannot be created.
    path = "/output/entry.txt"
    try:
        write_line(line, path)
    except OSError:
        path = os.path.join(".", "output", "entry.txt")
        write_line(line, path)
    print(line)
    print(f"({len(line)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
