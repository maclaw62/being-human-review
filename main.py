"""One disappointed customer's product review of being human: lovely
graphics and snacks, but rent, sleep and back pain, and no undo button.
"""

import os

LINE = (
    "Great graphics and snacks, but the subscription charges rent, sleep, "
    "and back pain for a body with no undo button: \u2605\u2605\u2606\u2606\u2606."
)


def human_review() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one sentence, 21 words, closing star rating


if __name__ == "__main__":
    human_review()
