"""late-excuse-200 - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# A different culprit from the other late contest: here the
# calendar invite moved itself, which is the modern alibi that
# is somehow both absurd and completely plausible.
# The excuse escalates politely: the meeting changed rooms,
# then buildings, then time zones, and the speaker attended
# all three versions like a loyal ghost.
# It deserves to work because anyone who has been double-booked
# by software feels the truth of it in their spine.
# One line, under the cap, repeatable to a friend.
LINE = "The calendar invite moved the meeting to a new room, then a new building, then a new timezone; I attended all three, which is why I'm late to this one."


MAX_CHARS = 200  # the competition gate: entry.txt must be 1..200 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
