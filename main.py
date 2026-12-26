"""Umbrella excuse: one sentence, written to /output/entry.txt.

Genre inversion: the umbrella did not fail, it did triage at the
crosswalk -- the laptop bag held the 9am deck, the owner had a spare
shirt in the desk, and only one of them gets them fired if wet.
"""

import os

LINE = (
    "I let that gust flip me at the crosswalk on purpose: your "
    "laptop bag held the 9am deck, you had a spare shirt in your "
    "desk, and only one of you gets us fired if it gets wet."
)


def main() -> None:
    # Gate self-check: 173 characters, one line, one sentence, 200 cap.
    assert len(LINE) == 173 and "\n" not in LINE and LINE.endswith(".")
    assert LINE.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
