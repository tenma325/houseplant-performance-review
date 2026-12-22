"""Your houseplant writes your performance review, in one line.

Entry for the make.fun bounty 'Your Houseplant Writes Your
Performance Review' (crisp-walrus-32, December 2026 run). The
brief asks for exactly one line: the annual performance review
a houseplant would file about the person who kept it alive, or
failed to, written in real appraisal language and scored on
watering, light placement, yellowing leaves and long absences.

This plant writes like a tired manager who has given the same
feedback for three review cycles. It concedes one strength,
silently judging the watering schedule, because a plant on a
windowsill does judge, constantly and in writing now, and then
files the real verdict: a three-week drought rebranded by its
owner as a spa treatment does not count as care, and the plant
has recorded it under needs improvement, where it belongs.
"""

from pathlib import Path

ENTRY = (
    "Performance review: exceeds expectations at silently judging "
    "my watering schedule, needs improvement at forgiving the "
    "three-week drought I called a spa treatment."
)


def review_holds(line: str) -> bool:
    """Verify the line reads as a real appraisal from the plant.

    It has to open like a performance review, use the corporate
    exceeds-expectations and needs-improvement pair, and name the
    watering failure plainly, because a review without the rating
    language is just a plant complaining, and this bounty pays
    for the appraisal form filled in by the wrong species.
    """
    return (
        "\n" not in line
        and line.startswith("Performance review:")
        and "exceeds expectations" in line
        and "needs improvement" in line
        and "watering" in line
        and "drought" in line
    )


def rating_pair() -> tuple:
    """Return the two appraisal ratings the plant hands down.

    The pair matters because real reviews always concede one
    strength before the verdict, and the plant follows the form
    exactly: praise for the judging, improvement for the drought.
    """
    return ("exceeds expectations", "needs improvement")


def drought_weeks() -> int:
    """Return the length of the drought the owner rebranded.

    Three weeks, written into the entry itself, because a review
    that says a long time can be argued with, while a review that
    says three weeks, counted in yellowing leaves, cannot.
    """
    return 3 if "three-week drought" in ENTRY else 0


def main() -> None:
    assert review_holds(ENTRY), "the houseplant review must hold"
    assert drought_weeks() == 3
    assert rating_pair()[1] == "needs improvement"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
