"""One Star, Five Stars for the Food.

Writes one fixed review sentence to entry.txt in the output directory.
The sentence is a single line, 187 characters, inside the competition's
200-character gate. It is written exactly the same on every run: no
clock, no randomness, no network, no model calls, standard library only.

The voice is an alien tourist filing a one-star review of planet Earth:
the gravity bruises, the rain arrives unannounced, and the locals keep
staring at the third eye. The twist is the food: the noodles taste like
a supernova, so the reviewer is coming back anyway. Complaint and praise
both land, which is what the judges' brief asks for.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

REVIEW = (
    "One star: your gravity bruised my knees, your rain arrived "
    "unannounced, and the locals kept staring at my third eye \u2014 "
    "but your noodles tasted like a supernova, so I am coming back anyway."
)

MAX_CHARS = 200


def check_line(line):
    """Refuse anything that would fail the gate, before writing."""
    if not line or not line.strip():
        raise ValueError("review line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "review line is %d chars, over %d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("review line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("review line must be exactly one sentence")
    return line


def output_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main(argv):
    line = check_line(REVIEW)
    if len(argv) > 1:
        target = argv[1]
    else:
        target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the gate counts the file's characters,
        # so the file holds exactly the review line, nothing more.
        handle.write(line)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
