#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line (make.fun, program/v1).

Writes a single line -- the cat's name and the real reason behind it --
to /output/entry.txt. Standard library only, fully deterministic,
no network, no input files.
"""

# The entry line. One line, English, name + reason in one stroke:
# the cat is called Socks because he has four white paws and no other
# white hair on him at all -- as if he stepped in a paint tray and
# walked off before it dried. Short, specific, and honest.
LINE = (
    "Socks \u2014 four white paws and not a single other white hair: "
    "he stepped in a paint tray and walked off before it dried."
)

import hashlib
import os
import sys


def main() -> int:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = LINE.strip()
    # Gate self-check: 1-280 UTF-8 characters, not whitespace only,
    # exactly one line.
    if not (1 <= len(text) <= 280) or not text.strip() or "\n" in text:
        print("gate check failed", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    data = text.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} bytes to {out_path}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
