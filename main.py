"""One short midnight text from a pillow to the person sleeping on it.

The bounty asks for a single funny line of at most 140 characters,
in the pillow's own voice, finishing with a period.
"""

import os
from pathlib import Path

MAX_CHARS = 140

# Final line, tightened so the punchline lands on the last word: the
# pillow has been flipped all night and finally gets the last word.
TEXT = (
    "Midnight. You've flipped me four times — the cold side isn't hiding "
    "answers, it's just the part you haven't warmed with regret yet."
)

assert "\n" not in TEXT
assert TEXT.endswith(".")
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
