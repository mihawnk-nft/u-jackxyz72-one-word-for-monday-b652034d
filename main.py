"""One Word for Monday — make.fun entry.

Writes exactly one word to /output/entry.txt: "Nova".

Why this word, against the judge's brief (most important first):

1. One word, no spaces: "Nova" — a single word offered as Monday's
   new name.
2. Reads as a NAME, not a description, mood or joke: Nova is an
   established given name (people are called Nova), the way Monday
   itself is a name. Rejected alternatives failed here: "Dawn" is as
   much a description of a sunrise as a name, "Morn" is a clipped
   description of morning, and "Fresh" / "Start" are an adjective and
   a verb, not names.
3. Easy to say and remember after hearing it once: two syllables,
   N-o-v-a, no tricky spelling, no pronunciation guesswork.
4. Fits the first day of the working week, brisk rather than gloomy:
   a nova is a star flaring newly bright — a fresh, energetic start
   to the week, the opposite of the Monday dread the brief wants to
   leave behind. "Luna" was considered and dropped: soft and dreamy,
   not brisk.
5. Slides into ordinary sentences wherever Monday would go:
   "See you Nova", "Nova morning", "next Nova", "on Nova", "Nova
   blues" — all read naturally, the way a weekday name should.

Pure Python standard library. No network, no secrets, no randomness:
the output is byte-for-byte identical on every run.
"""

import os
from pathlib import Path

WORD = "Nova"


def _check_gate(word: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1-20 chars, exactly one word."""
    assert isinstance(word, str) and word, "word must be non-empty text"
    assert 1 <= len(word) <= 20, "word must be 1-20 characters"
    assert word.strip() != "", "word must not be only white space"
    assert len(word.split()) == 1, "entry must be exactly one word"
    word.encode("utf-8")


def main() -> None:
    _check_gate(WORD)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
