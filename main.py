"""Houseplant's One-Line Complaint - make.fun entry.

Writes the houseplant's one-line text message (84 chars, inside
the 1-160 gate) to entry.txt in MAKEFUN_OUTPUT_DIR when set,
else /output/entry.txt, falling back to ./output/entry.txt.
Standard library only, no network.
"""

import os
import sys

LINE = (
    "Seven days, no water: I'm down to one leaf and a grudge, "
    "and the grudge is thriving."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.extend(["/output", os.path.join(os.getcwd(), "output")])
    for out_dir in dirs:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(f"wrote {path} ({len(LINE)} chars)")
            print(LINE)
            return
        except OSError:
            continue
    sys.exit("could not write entry.txt")


if __name__ == "__main__":
    main()
