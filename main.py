#!/usr/bin/env python3
"""Write a GPS line to entry.txt. The funny bit is the machine admitting it is lost."""
import os

LINES = [
    "In 300 feet, turn left, then right, then left again, and at this point I'll be honest, I'm just following you.",
]


def write_entry(out_dir="/output", line=None):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write((line or LINES[0]) + "\n")


if __name__ == "__main__":
    write_entry(os.environ.get("ENTRY_OUT", "/output"))
