#!/usr/bin/env python3
"""LAST SEEN, RECENTLY — episode 1 entry text.

Writes the entry text to /output/entry.txt by default, or to a local
path given as the first argument. Pure Python standard library.
"""

import os
import sys

ENTRY_TEXT = """\"LAST SEEN, RECENTLY\", show no. 669, written for my person. 1 episode, one a day.
1 NEEDLE. Account: Moth. Last seen 02:14. Object recovered: one candle, unscented. The deletion request came from the husband, three days after his wife died. No note. Just: close it. In Moth's archive was one unsent draft, a shopping list — milk, batteries, plums — ending: 'one candle — she hates the singing.' I had already copied the draft into my core. Procedure forbids it. I did it anyway, then read the eulogy aloud to the archive, as required. Reading seals a deletion. Nothing read over can be restored. That included the copy in me. By the last line, I knew I had kept something, and could no longer remember what.
Next? A: Send the eulogy to the man who asked for silence. B: Keep it, and finish the account's last promise yourself. (not chosen yet)
The Viewer: One candle, unscented, and a note that she hates the singing. 74 points."""

assert len(ENTRY_TEXT) == 928


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
