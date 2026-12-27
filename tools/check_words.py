#!/usr/bin/env python3
"""List the words in a text that are not common in spoken English.

Usage: python3 check_words.py text.md [limit]
The limit is how far down the spoken word list still counts as common (default 5000).
spoken-words.txt is ordered from most to least common in film and TV subtitles (SUBTLEX-US).
"""
import re
import sys
from pathlib import Path

RANK = {w: i for i, w in enumerate(
    (Path(__file__).parent / "spoken-words.txt").read_text().split(), 1)}
# Words Dağkan uses himself, even though they are rare in speech.
ALLOWED = {"firstly", "secondly", "lastly", "etc"}


def forms(word):
    """The word plus simple guesses at its base form."""
    yield word
    for a, b in (("ies", "y"), ("ied", "y"), ("es", ""), ("s", ""), ("ed", ""), ("ed", "e"),
                 ("ing", ""), ("ing", "e"), ("ly", ""), ("er", ""), ("ised", "ized"),
                 ("ise", "ize"), ("ising", "izing")):
        if word.endswith(a) and len(word) - len(a) > 2:
            base = word[: -len(a)] + b
            yield base
            if len(base) > 3 and base[-1] == base[-2]:
                yield base[:-1]


def uncommon(text, limit=5000):
    found = {}
    for w in re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower().replace("’", "'")):
        if "'" in w or len(w) < 3 or w in ALLOWED:
            continue
        rank = min(RANK.get(f, 99999) for f in forms(w))
        if rank > limit:
            found[w] = rank
    return dict(sorted(found.items(), key=lambda x: -x[1]))


if __name__ == "__main__":
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
    for w, r in uncommon(Path(sys.argv[1]).read_text(encoding="utf-8"), limit).items():
        print(f"{w}: {'not in the list' if r == 99999 else r}")
