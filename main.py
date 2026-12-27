"""Entry program: a kitchen smoke detector reviews the burnt dinner.

The detector watched the whole disaster from the ceiling, so its review
reads like a restaurant critic's card: portion, flavor, dessert, and the
chef's own excuse for all of it.
"""

import os
from pathlib import Path

# One star, three courses of smoke, and the chef's excuse as the punchline.
REVIEW = (
    "★☆☆☆☆ Portion: smoke. Flavor: smoke. "
    "Dessert: opening every window in February. "
    'Chef calls this "cajun style."'
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def write_review(review: str) -> None:
    # Gate: one line, 1-180 characters, never only whitespace.
    assert "\n" not in review and 1 <= len(review) <= 180 and review.strip()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_review(REVIEW)
