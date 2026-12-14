"""Funniest one-line excuse your alarm clock would give, for make.fun.

Candidates are scored against the brief in order: (1) it is really the
alarm clock speaking, in one line, (2) freshness of mechanism,
(3) tightness, (4) spoken plausibility, (5) good nature. The winner is
written to /output/entry.txt (or a path given for local testing).
"""
import os

CANDIDATES = [
    ("I rang at six, you negotiated like a hostage, and somehow I am the "
     "one who got snoozed into a confession.",
     (5, 5, 4, 5, 5)),
    ("I did my job at six; you promoted me to five more minutes, nine "
     "times, then blamed the management.",
     (5, 4, 5, 5, 5)),
    ("You set me for six, argued with me till seven, and now I have to "
     "explain your morning to your boss.",
     (5, 3, 5, 5, 5)),
    ("I screamed at dawn, you patted me like a pet, and we both agreed "
     "to pretend that counted as waking up.",
     (5, 4, 4, 5, 5)),
    ("For the record, I rang on time; the human filed an appeal and won "
     "on a technicality called the snooze button.",
     (5, 4, 4, 4, 5)),
    ("I woke the cat, the neighbors, and possibly the dead, but the one "
     "person I was hired for slept through the concert.",
     (5, 3, 4, 5, 5)),
    ("You asked me to be loud, then acted betrayed, like I had personally "
     "invented mornings to ruin yours.",
     (5, 3, 5, 5, 4)),
    ("I rang, you groaned, the pillow won the election, and I was "
     "demoted to background music.",
     (5, 4, 5, 5, 5)),
    ("I kept my promise at six; you kept yours to nobody, then asked me "
     "to lie about the time.",
     (5, 4, 5, 5, 4)),
]


def choose():
    """Return the candidate the weighted brief ranks first overall."""
    weights = (3, 3, 2, 1, 1)
    return max(CANDIDATES,
               key=lambda c: sum(w * s for w, s in zip(weights, c[1])))[0]


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(choose() + "\n")


if __name__ == "__main__":
    main()
