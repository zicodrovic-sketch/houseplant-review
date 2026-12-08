"""Houseplant's one-line performance review of its human caretaker.

The plant, perched on the windowsill, has watched every date its human
brought home — and files its verdict in a single line.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires 1-199 characters of non-whitespace UTF-8 text, so the
line is validated before it is written.
"""

import os

LINE = "From this sill, I've reviewed your dating life: everyone gets introduced to me, and nobody survives the second date."


def main():
    # Gate: 1-199 chars, single line, not only whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
