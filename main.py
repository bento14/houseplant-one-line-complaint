"""Houseplant's One-Line Complaint — entry for make.fun.

Writes the houseplant's text message to entry.txt in
MAKEFUN_OUTPUT_DIR when set, else /output/entry.txt (falling back
to ./output/entry.txt when /output is not writable).
Standard library only, no network. The line is 84 characters,
inside the 1-160 character gate.
"""

import os
import sys

LINE = (
    "Seven days, no water: I'm down to one leaf and a grudge, "
    "and the grudge is thriving."
)


def main() -> None:
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", os.path.join(os.getcwd(), "output")])
    for out_dir in candidates:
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
    sys.exit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
