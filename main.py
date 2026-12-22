"""Your Phone at 3%: one-line comedy entry.

Three candidates were drafted and compared pairwise:
1. A will/cloud-photo list joke -- specific, but the list slows the punch.
2. An accusation that the owner left the charger at home -- clearest twist.
3. An honest-at-3% ex-texts joke -- punchy, but the ex angle is familiar.
Candidate 2 beat 1 on economy and 3 on freshness, so it was selected.
Revision: added "again" for character and tightened the final clause.
"""

import os

LINE = (
    "Don't tell my charger I love him \u2014 you left him home again. "
    "This isn't low battery; it's abandonment."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
