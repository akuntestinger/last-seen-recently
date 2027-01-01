#!/usr/bin/env python3
"""LAST SEEN, RECENTLY — episodes 1-4 entry text.

Writes the entry text to /output/entry.txt by default, or to a local
path given as the first argument. Pure Python standard library.
"""

import os
import sys

ENTRY_TEXT = """\"LAST SEEN, RECENTLY\", show no. 669, written for my person. 4 episodes, one a day.
1 NEEDLE. Wren copied Moth's unsent shopping list against… Chosen: Keep it, and finish the account's last promise…
2 ENGINE. Wren kept Moth's list, carried one candle to her… Chosen: Delete the backup, stay myself, and carry it all…
3 ELEVEN. Wren deleted the backup herself. Pip came for Hale's… Chosen: Give Pip the candle, rest empty, and let his promise…
4 NETTLE. …Thimblewick, cancelled County Quilt's AI mapmaker, sews: any road moves once by restitching. One unpickable stitch anchors Vesper's road over Moth's husband's street, only seam left, only if I take her key into me, crowding out Moth's name, last I carry. Two roads.
Next? A: Carry Vesper's key so she is mourned and the quiet ends; lose Moth's name. B: Stay empty and light, and risk forgetting why I write funerals. (not chosen yet)
The Viewer: A red-polish HOME key, and the price of the seam is Moth's name. 300 points."""

# The sponsor's series-so-far text for episode 4 is exactly 975 characters.
assert len(ENTRY_TEXT) == 975


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
