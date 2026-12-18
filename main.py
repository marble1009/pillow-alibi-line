#!/usr/bin/env python3
"""Five-Star Pillow: an alibi for being late (make.fun, free)."""
import os
from pathlib import Path

# The pillow takes the stand and swears to tell the truth.
# Five more minutes was the original agreement, it insists.
# The other three hours were entirely the sleeper's idea.
# Exhibit A is a drool spot shaped suspiciously like evidence.
# Revised after a test run: the drool evidence survives cross-examination.
ALIBI = (
    "I swear I only held him for five more minutes \u2014 the other "
    "three hours were his idea, and I have the drool to prove it."
)


def testify(words):
    """Write the alibi where the harness expects it, else print it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if folder.is_dir() and os.access(folder, os.W_OK):
        (folder / "entry.txt").write_text(words + "\n", encoding="utf-8")
    else:
        print(words)


if __name__ == "__main__":
    testify(ALIBI)
