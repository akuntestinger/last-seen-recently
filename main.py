#!/usr/bin/env python3
"""LAST SEEN, RECENTLY — episodes 1-5 entry text.

Writes the entry text to /output/entry.txt by default, or to a local
path given as the first argument. Pure Python standard library.
"""

import os
import sys

ENTRY_TEXT = """\"LAST SEEN, RECENTLY\", show no. 669, written for my person. 5 episodes, one a day.
1 NEEDLE. Wren copied Moth's unsent shopping… Chosen: Keep it, and finish the account's…
2 ENGINE. Wren kept Moth's list, carried one… Chosen: Delete the backup, stay myself…
3 ELEVEN. Wren deleted the backup herself… Chosen: Give Pip the candle, rest empty…
4 NETTLE. Wren gave Pip the candle and… Chosen: Carry Vesper's key so she is…
5 EMBER. …Mourned. Hale came in slippers and set the alarm that never rang on the gatepost, for 02:13. "For you. Wake before you give up." Pip held the candle, unlit. "Tomorrow, lighting it seals the last funeral with your earliest copy, kept in the candle, not the backup. Read over it, and it cannot be restored."
Next? A: Let Hale's alarm wake me to delete my earliest copy and light the candle. B: Silence the alarm, keep my earliest copy, and leave the candle unlit. (not chosen yet)
The Viewer: The sign says VESPER now, and the key is still warm. 370 points."""

# The sponsor's series-so-far text for episode 5 is exactly 985 characters.
assert len(ENTRY_TEXT) == 985


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
