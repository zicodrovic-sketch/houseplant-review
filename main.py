"""Houseplant's one-line performance review of its human caretaker.

The plant files a formal grievance: the cat chews its leaves, and the
human's idea of security is negotiating with the cat using a cucumber
as counsel. One star out of five.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate requires 1-199 characters of non-whitespace UTF-8 text, so the
line is validated before it is written.
"""

import os

LINE = "You let your cat chew my leaves, then negotiate with it using a cucumber as counsel; 1/5 stars, security is mostly produce."


def main():
    # Gate: 1-199 chars, single line, not only whitespace.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    # Format guard: a review line must carry its star verdict, so a future
    # edit that drops the rating fails loudly instead of submitting a
    # rating-less line.
    assert "stars" in LINE, "review line must include its star rating"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
