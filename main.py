#!/usr/bin/env python3
"""Five-Star Pillow (make.fun, free entry)."""
import os

# The pillow pleads excellent service.
LINE = "Your Honor, I held his head all night — if he woke up late, that's not kidnapping, that's five-star customer service."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
