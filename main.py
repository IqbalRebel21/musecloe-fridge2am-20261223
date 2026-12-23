#!/usr/bin/env python3
"""The 2 AM Fridge Excuse — one-line entry builder.

Gate (from competition.yaml): /output/entry.txt must be UTF-8 text of
1 to 100 characters, not only white space. The brief also keeps the
line under 15 words, so this program enforces at most 14 words.

Judge brief, most important first:
  1. On subject: a smart fridge's excuse at 2 AM, snacks gone.
  2. A real laugh from the fridge's helplessness or guilt.
  3. A fresh, surprising comic idea, not the first stock joke.
  4. The fridge itself speaking, with attitude or remorse.
  5. Tight and punchy; every word carries weight.

Method (from makefun-learn/tulisan-lucu.md): generate a pool, kill the
first obvious ideas (diet jokes, sleepwalking, "you ate them"), score
each survivor on the judge's own criteria, then run a pairwise
tournament — the same way the judge compares entries two at a time.
Techniques stacked in the winner: personification (the fridge guards
the snack bravely) + smart-fridge feature (password protection) +
stakes/helplessness (surrender under threat to its power cord, i.e.
its life), a specific snack (the last cheesecake), and the punch
word last ("cord").
"""

import os
import sys

MAX_WORDS = 14          # brief: under 15 words
MAX_CHARS = 100         # gate: 1..100 characters
MIN_CHARS = 1

# Each candidate: (line, scores) where scores follow the judge brief:
# (on_subject, helpless_laugh, fresh, voice, tight), each 0..5.
POOL = [
    # --- first obvious ideas, kept only to be beaten ---
    ("I am protecting your diet. The snacks agreed to leave.",
     (4, 2, 1, 3, 4)),
    ("You sleepwalked here at 2 a.m. and ate everything yourself.",
     (5, 2, 1, 2, 3)),
    ("The snacks are gone because somebody kept opening me.",
     (5, 1, 1, 2, 3)),
    # --- survivors ---
    ("At 1:58 you ate the tiramisu standing up. I witnessed everything.",
     (5, 3, 3, 4, 5)),
    ("I hid the bacon behind kale. You moved the kale like furniture.",
     (4, 3, 4, 3, 5)),
    ("I ordered more snacks. Your card declined; I am also embarrassed.",
     (5, 4, 3, 4, 5)),
    ("Blame the door light: it spotlighted the cake beautifully.",
     (4, 3, 4, 4, 5)),
    ("I kept the cake safe all evening. From everyone except its owner.",
     (4, 3, 3, 4, 5)),
    ("Your 1 a.m. self ate the dumplings and made me promise silence.",
     (5, 3, 3, 4, 4)),
    ("I rationed your cookies bravely, until you threatened my power cord.",
     (5, 5, 4, 5, 5)),
    ("At 2 a.m. I password-protected the pudding. You guessed: beep.",
     (5, 4, 5, 5, 5)),
    ("I bravely password-protected the last cheesecake until you threatened my power cord.",
     (5, 5, 5, 5, 5)),
]

# Judge weights: criteria are ordered most-important-first, so earlier
# criteria weigh more; a later one only decides on a big difference.
WEIGHTS = (5, 4, 3, 2, 1)


def word_count(line):
    return len(line.split())


def validate(line):
    """Enforce the gate plus the brief's word cap. Returns the line."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d..%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line)))
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if word_count(line) > MAX_WORDS:
        raise ValueError(
            "entry must be under 15 words, got %d" % word_count(line))
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def score(scores):
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pairwise(a, b):
    """Return the winner of two (line, scores) candidates.

    Higher weighted judge score wins; an exact tie goes to the
    shorter text, mirroring the competition's own tie-break.
    """
    sa, sb = score(a[1]), score(b[1])
    if sa != sb:
        return a if sa > sb else b
    return a if len(a[0].encode("utf-8")) <= len(b[0].encode("utf-8")) else b


def pick_winner(pool):
    """Round-robin pairwise tournament; most wins takes the entry."""
    wins = {line: 0 for line, _ in pool}
    for i in range(len(pool)):
        for j in range(i + 1, len(pool)):
            winner = pairwise(pool[i], pool[j])
            wins[winner[0]] += 1
    best = max(pool, key=lambda c: (wins[c[0]], score(c[1]),
                                    -len(c[0].encode("utf-8"))))
    return best, wins


def main(argv):
    for line, _ in POOL:
        validate(line)
    (line, _), wins = pick_winner(POOL)
    validate(line)

    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)

    print("winner (%d/%d pairwise wins): %s" % (wins[line], len(POOL) - 1, line))
    print("words: %d (cap <15)  chars: %d (gate 1..100)"
          % (word_count(line), len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
