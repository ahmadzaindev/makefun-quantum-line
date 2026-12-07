"""Quantum One-Liner Sprint — one funny line in a quantum voice.

At most 280 characters. The program scores its candidates the way the
brief's judge does: on quantum subject first, then a real laugh through
a turn of wit rather than a pun bolted onto jargon, then an idea that
is not the first obvious gag, then a voice curious about its own
strangeness, then nothing left in the line that the joke does not need.
"""

import os

CANDIDATES = [
    "A quantum computer does not guess wrong; it explores every wrong answer in parallel and decoheres into confidence.",
    "I am a quantum computer: I have considered every answer, and "
    "the one I am most confident about is that I need you to stop "
    "looking at me.",
    "I tried to keep a secret, but entanglement means somewhere a "
    "particle already knows, and it answers questions about me "
    "instantly.",
    "My qubits are in superposition, which is physics for 'I have "
    "not decided, and I am doing it at scale'.",
    "Schrodinger's cat filed a complaint: being observed only when "
    "convenient is not a personality, it is a workflow.",
    "A quantum computer never guesses wrong; it explores every "
    "wrong answer at once and bills you for the parallelism.",
    "I measured myself before coffee and collapsed into a worse "
    "mood; observe me after, when the outcome improves.",
    "Decoherence is my error message for 'the universe touched my "
    "homework'.",
    "I do not have impostor syndrome; I have superposition, and "
    "both of me are faking it.",
]

# On subject: quantum physics, superposition, entanglement, the cat.
SUBJECT = ("quantum", "qubit", "superposition", "entanglement",
           "schrodinger", "decoherence", "collapsed", "measured")
# A voice curious about its own strangeness, not lecturing.
VOICE = ("i am", "my qubits", "i measured", "observe me", "i do not",
         "collapsed into",
         "my error message")
# Turns of wit: the line pivots instead of explaining.
WIT = ("stop looking at me", "answers questions about me", "at scale",
       "workflow", "bills you", "before coffee", "homework",
       "faking it", "outcome improves")
# The first obvious gag, and jargon for its own sake: no freshness.
CLICHES = ("both dead and alive", "dead and alive", "cat is dead",
           "spooky action", "wave function", "probability amplitude")


def score(text):
    low = text.lower()
    points = 0
    points += 6 * sum(w in low for w in SUBJECT)   # on subject first
    points += 5 * sum(w in low for w in WIT)       # wit before jargon
    points += 4 * sum(w in low for w in VOICE)     # the computer speaks
    points -= 12 * sum(w in low for w in CLICHES)  # the obvious gag
    if ":" in text or ";" in text:
        points += 3                                # setup, then turn
    if "\n" in text:
        points -= 50                               # a single line
    if len(text) > 280:
        points -= 100                              # hard gate
    points -= abs(len(text) - 125) // 20           # lands in one go
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 280, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
