"""A houseplant finally texts back.

The owner forgot the watering can for seven straight days.
This little program writes the plant's one-line reply to
entry.txt, where the comedy judge will read it.
"""

import os
import pathlib
import sys

# The complaint itself, after a second editing pass for
# tightness: the week is named first, the surviving leaf
# sets the stakes, and the thriving grudge lands last as
# the punchline, so the menace reads in a single breath.
COMPLAINT = (
    "Seven days, no water: I'm down to one leaf and a grudge, "
    "and the grudge is thriving."
)

MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text):
    """Refuse anything outside the one-line gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("line outside the 1-160 character gate")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text:
        raise ValueError("complaint must stay on one line")
    return text


def candidate_dirs():
    """Yield output folders in the order we should try them."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        yield pathlib.Path(chosen)
    yield pathlib.Path("/output")
    yield pathlib.Path.cwd() / "output"


def write_entry(text):
    """Write the complaint to the first folder that accepts it."""
    last_error = None
    for folder in candidate_dirs():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text, encoding="utf-8")
            return target
        except OSError as error:
            last_error = error
    raise RuntimeError(f"nowhere writable for entry.txt: {last_error}")


def main():
    line = check_gate(COMPLAINT)
    written = write_entry(line)
    print(f"entry written to {written}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
