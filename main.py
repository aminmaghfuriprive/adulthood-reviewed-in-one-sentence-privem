"""Adulthood, Reviewed in One Sentence — entry program (make.fun program/v1).

Writes the one-sentence review to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The review is a fixed string, 19 words / 105 characters (gate: 1-160
characters, at most 25 words, one sentence, one line), written with no
trailing newline so the file is exactly the review. No randomness, no clock,
no network: the two grading runs write identical bytes.
"""

import os

REVIEW = (
    "One star: I ordered freedom and got a Sunday evening dreading Monday "
    "and a back that hurts from sleeping."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
