#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the honest review a cat would
give its human.

One star, three grievances, one collection: he locks the doors and
hogs the warm laptop, so at 3am the cat sprints across his face —
rent is due, human.
"""

import os

ENTRY = "One star: he locks the doors and hogs the warm laptop, so at 3am I sprint across his face \u2014 rent is due, human."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
