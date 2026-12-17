#!/usr/bin/env python3
"""A cat's resignation letter, in a single line of at most 25 words.

The humour is the workplace framing: dawn yowling becomes unpaid
overtime and the litter box becomes a disappointing office, so the
cat quits like an underpaid employee rather than just wandering off.

The text is normalised and validated against the brief before it is
written to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
from pathlib import Path

MAX_WORDS = 25

LINE = "Dear staff, I resign effective immediately: the 6 a.m. yowling was unpaid overtime, and my litter box still isn't corner-office material."


def normalize(text: str) -> str:
    """Collapse whitespace runs so counts match what the judge sees."""
    return " ".join(text.split())


def word_count(text: str) -> int:
    """Count whitespace-separated words, the brief's unit of length."""
    return len(text.split())


def headroom_words(text: str) -> int:
    """Words to spare under the cap; negative means the brief is broken."""
    return MAX_WORDS - word_count(text)


def validate(text: str) -> str:
    """Enforce the brief: non-empty, one line, at most 25 words."""
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert headroom_words(text) >= 0, (
        f"entry is {word_count(text)} words, cap is {MAX_WORDS}"
    )
    assert text.startswith("Dear staff,"), "a resignation needs an addressee"
    assert text == normalize(text), "entry must have single spaces only"
    return text


def write_entry(text: str) -> Path:
    """Write entry.txt and read it back to prove the bytes landed."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text + "\n"
    return path


def main() -> None:
    text = validate(normalize(LINE))
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
