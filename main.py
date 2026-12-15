# fridge-texts-01 entry (Python 3.13, standard library only).
#
# Writes one short line to /output/entry.txt: the text a fridge would
# send its owner at 3am. The gate takes UTF-8 text of 1 to 160
# characters, so the line is written with no trailing line end.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The voice: dry, slightly needy, oddly observant about the kitchen
# after midnight. Not a mascot, not a slogan -- an appliance that has
# watched the same ritual four times tonight and has notes.

import os
from pathlib import Path

# First draft kept the joke on the repeated door-opening. The detail
# that sells it is specificity: a time, a count, and one named food
# that is clearly not going to improve by being looked at again.
LINE = (
    "3:04am. Fourth time you've opened me, stared, and left. "
    "The leftover rice isn't changing, and my light isn't "
    "therapy. Eat, or admit you wanted company."
)


def main() -> None:
    # Fail loudly in development rather than ship an invalid entry:
    # the sealed gate only accepts 1..160 characters.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
