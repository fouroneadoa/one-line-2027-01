"""One Line, 2027 -- writes the winning sentence to entry.txt.

Stdlib only. Output dir: MAKEFUN_OUTPUT_DIR first, then OUT_DIR,
then /output. Writes the sentence exactly, with no trailing newline,
so the file is 1-200 characters of UTF-8 text.
"""

import os

LINE = (
    "Gold clears $5,000 in 2027, and the loudest sellers will be the "
    "banks that spent a decade mocking it, selling the rock to buy "
    "Bitcoin at $250,000."
)


def main():
    text = LINE.strip()
    # Gate self-check: 1-200 chars, one sentence, no trailing newline.
    assert 1 <= len(text) <= 200, len(text)
    assert text.count(".") == 1 and text.endswith("."), text
    assert "\n" not in text, text
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
