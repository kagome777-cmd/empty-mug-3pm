"""Empty Mug — one-line make.fun entry.

Writes the empty mug's 3 PM message to its owner to /output/entry.txt.
The LINE string is the entry and must stay byte-for-byte identical;
only this header comment may change.
"""
import os

# The entry: the empty mug texts its owner at 3 PM — it is empty, the
# houseplant "heard everything", and it threatens to repeat what the owner
# said about their boss at 9:04 unless it gets refilled. The line must stay
# byte-for-byte identical; it is written with no trailing newline.
LINE = "It's 3 PM, I'm empty, and the plant heard everything. Refill me, or I repeat what you said about your boss at 9:04."

OUTPUT_PATH = "/output/entry.txt"

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
