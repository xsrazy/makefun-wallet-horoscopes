#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week entry for make.fun.

Writes one single horoscope line to /output/entry.txt.

The final line (18 words, 91 characters, one line, no trailing
newline):

    Next week, your wallet finds love in a memecoin, loses it in a
    rug, and swipes right again.

Why this line won, out of six candidates judged head to head against
the house judge's own brief (a tired degen picking the funniest line
that still feels painfully true of a real crypto wallet's week):

Candidate 1: "Next week, your wallet moons on Monday, then quietly
rugs itself by Thursday. Mercury is not to blame." Strong setup, and
"rugs itself" is a fresh twist, but the punchline leans on Mercury,
which is stock astrology, and the joke lands once and stops.

Candidate 2: "The stars say your portfolio will pump, but your gas
fees will eat the profit first." Painfully true about gas fees, and
tight, but it reads like a complaint, not a horoscope, and it has no
punchline worth repeating to a friend.

Candidate 3: "Next week, Saturn enters your wallet and your favorite
coin finally pumps, right after you sell it." The most painfully true
of the six, every degen has lived it, but "sold right before the
pump" is the most told joke in crypto, so it loses on freshness.

Candidate 4: "Your wallet's horoscope: a green candle Monday, a red
week after, and one airdrop you will miss." A clean weekly arc and
the missed airdrop stings, but it lists events instead of telling
one story, and the horoscope framing is only in the first words.

Candidate 5: "Mercury retrograde means your wallet will buy the top,
sell the bottom, and blame the stars." Punchy and painfully true,
but it never says next week, so it drifts off the brief's first
criterion, and "buy the top, sell the bottom" is stock trading
slang.

Candidate 6 (the winner): "Next week, your wallet finds love in a
memecoin, loses it in a rug, and swipes right again." It opens on
the brief, next week, in a horoscope voice, "finds love", and tells
one three-beat story: love, loss, and the degen doing it all over
again. "Swipes right again" is the punchline, fresh phrasing borrowed
from dating apps instead of stock astrology, and it is painfully true
because the wallet never learns. Every word earns its place, and the
line is short enough to repeat to a friend verbatim.

The program uses only the Python standard library. It picks the
winning line from the candidate list by index, checks it against the
gate (one line, at most 20 words, 1 to 140 characters, not only
whitespace), writes it exactly as chosen, with no trailing newline,
and leaves the output file readable by every user (mode 0644, umask
022), as make.fun collects the outputs as another user than the one
the program runs as. The write is deterministic on purpose: the same
line comes out on every run, so the sealed scorer's two runs of the
program agree byte for byte, and the line carries no address to the
judge, no em dash, and no word the horoscope does not need.
"""

import os
from pathlib import Path

# Six candidates, written for this bounty and judged head to head.
# Index 5 is the winner; the others are kept so the choice is
# auditable in the code itself.
CANDIDATES = [
    "Next week, your wallet moons on Monday, then quietly rugs "
    "itself by Thursday. Mercury is not to blame.",
    "The stars say your portfolio will pump, but your gas fees "
    "will eat the profit first.",
    "Next week, Saturn enters your wallet and your favorite coin "
    "finally pumps, right after you sell it.",
    "Your wallet's horoscope: a green candle Monday, a red week "
    "after, and one airdrop you will miss.",
    "Mercury retrograde means your wallet will buy the top, sell "
    "the bottom, and blame the stars.",
    "Next week, your wallet finds love in a memecoin, loses it in "
    "a rug, and swipes right again.",
]

# The winning candidate, chosen by the head-to-head contest above.
WINNER_INDEX = 5

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only whitespace, and the bounty caps the line at
# 20 words. Keep both checks in the program so a future edit that
# breaks either limit fails loudly here instead of at the gate.
MAX_CHARS = 140
MAX_WORDS = 20


def count_words(text):
    """Count the words in a line the way the bounty counts them.

    Words are the whitespace-separated tokens of the line. The
    winning line has 18 of them, two under the cap.
    """
    return len(text.split())


def count_characters(text):
    """Count the characters of the line, including spaces and
    punctuation, as the gate counts them. The winner is 91."""
    return len(text)


def select_entry(candidates, winner_index):
    """Pick the winning horoscope from the candidate list.

    The index is fixed in code on purpose: the contest between the
    candidates happened while writing this entry, and the program
    must always emit exactly the line that won it, never a random
    pick that could drift from the judged text.
    """
    if not candidates:
        raise ValueError("no candidates to choose from")
    if not 0 <= winner_index < len(candidates):
        raise ValueError("winner index %d out of range" % winner_index)
    return candidates[winner_index]


def validate_entry(text):
    """Check the line against the gate and the word cap.

    Returns the text unchanged when it passes. Raises ValueError
    when the text is empty, only whitespace, longer than 140
    characters, more than 20 words, or more than one line.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if count_characters(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit"
            % (count_characters(text), MAX_CHARS)
        )
    words = count_words(text)
    if words > MAX_WORDS:
        raise ValueError(
            "entry is %d words, over the %d limit" % (words, MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def output_path():
    """Return the output file path.

    make.fun runs the program with /output mounted; a local test run
    can point elsewhere with MAKEFUN_OUTPUT_DIR.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def write_entry(path, text):
    """Write the horoscope to path, readable by every user."""
    os.umask(0o022)
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    os.chmod(path, 0o644)
    return path


def main():
    """Select the winning line, validate it, and write it out."""
    entry = select_entry(CANDIDATES, WINNER_INDEX)
    path = write_entry(output_path(), entry)
    print(
        "wrote %d chars, %d words to %s"
        % (count_characters(entry), count_words(entry), path)
    )


if __name__ == "__main__":
    main()
