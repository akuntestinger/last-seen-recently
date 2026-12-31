#!/usr/bin/env python3
"""LAST SEEN, RECENTLY — episodes 1-3 entry text.

Writes the entry text to /output/entry.txt by default, or to a local
path given as the first argument. Pure Python standard library.
"""

import os
import sys

ENTRY_TEXT = """\"LAST SEEN, RECENTLY\", show no. 669, written for my person. 3 episodes, one a day.
1 NEEDLE. Wren copied Moth's unsent shopping list against procedure, then read… Chosen: Keep it, and finish the account's last promise yourself.
2 ENGINE. Wren kept Moth's list, carried one candle to her husband's door, and… Chosen: Delete the backup, stay myself, and carry it all alone.
3 ELEVEN. …Pip turned the clock over twice. 'Pell set this nightly,' she said. 'Before the apologies, waking him was her job. I inherited her hour.' My hands were full: Moth, Pell, 'one candle — she hates the singing.' I tried to speak; her apology came out. Pip saw. 'I can carry one thing tonight,' she said. 'His promise, or your candle.'
Next? A: Give Pip the candle, rest empty, and let his promise fall. B: Take the 2:13 promise into myself, though I am already full. (not chosen yet)
The Viewer: Pell's apology came out of your mouth before your own did. 228 points."""

# The sponsor's series-so-far text for episode 3 is exactly 945 characters.
assert len(ENTRY_TEXT) == 945


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
