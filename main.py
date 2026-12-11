#!/usr/bin/env python3
"""Write a short, warm letter to a friend after their first crypto mistake.

The letter's single lesson: conviction you cannot state in one plain
sentence is borrowed, and borrowed conviction vanishes at the first
red candle. Write the sentence before buying; if it stays blank, wait.
"""
import os

LETTER = """Hey,

I know that sick feeling: you buy while the group chat cheers, then panic-sell an hour later and sit refreshing the chart, hoping it will undo itself. I've been there. You're not foolish. You're new.

Here's the one thing I wish someone had told me: if you can't say in one plain sentence why you own something, you're borrowing someone else's conviction, and borrowed conviction vanishes at the first red candle. Next time, write that sentence before you buy. If the page stays blank, wait.

You paid a small tuition early, while the stakes were small. Keep the lesson, let the shame go, and call me before the next trade. We'll read your sentence together.

— Me"""


def validate(text: str) -> str:
    """Gate check: 1-700 characters, not only whitespace."""
    if not 1 <= len(text) <= 700:
        raise ValueError(f"letter is {len(text)} characters, gate is 1-700")
    if not text.strip():
        raise ValueError("letter is only whitespace")
    return text


def main() -> None:
    text = validate(LETTER)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
