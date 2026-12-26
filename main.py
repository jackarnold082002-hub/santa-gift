#!/usr/bin/env python3
"""The gift Santa never gives - a make.fun entry.

Prints the piece: the one gift that is on no list and in no sack. It
lands because every kid who ever wrote a letter knows the real wish
was never a toy at all - it was the one night the house felt
completely safe and loud with people who stayed.

The piece is built sentence by sentence - the wish, the gifts Santa
does leave, and the one he keeps - so each beat reads clearly while
the printed result stays a single line.
"""

# The real wish behind the letters: an ordinary evening, intact.
THE_WISH = (
    "Santa never gives the one thing half the letters are really "
    "asking for, because it does not fit in the sack: one more "
    "ordinary evening with everybody still in it - grandad asleep "
    "in the armchair mid-sentence, the good biscuits not saved "
    "for guests, nobody checking the clock for a train time."
)

# What Santa leaves instead: the toys that do fit in the sack.
WHAT_HE_LEAVES = "He leaves the bike, the game, the doll."

# The closing beat: the evening itself is the unfinished toy.
THE_KEEPING = (
    "The evening he keeps, and it is the only toy in the "
    "workshop that is never finished."
)


def piece_sentences() -> list[str]:
    """Return the piece's sentences in order: the wish, what he leaves, the keeping."""
    return [THE_WISH, WHAT_HE_LEAVES, THE_KEEPING]


def build_piece() -> str:
    """Join the sentences into the single line to print."""
    return " ".join(piece_sentences())


def main() -> None:
    """Print the piece about the gift Santa never gives."""
    print(build_piece())


if __name__ == "__main__":
    main()
