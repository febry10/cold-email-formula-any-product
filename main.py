#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula (<=1000 characters) to
/output/entry.txt. Deterministic: no network, no randomness, no
environment input.
"""

import os

FORMULA = """SUBJECTS
1. [Company]: [result] in [timeframe]?
2. [Name], quick question about [goal]
3. Saw [recent win]

Hi [Name] — noticed [recent win, e.g. you hired 3 AEs in March]. Most [role]s I talk to want [result, e.g. 31% more replies] without adding headcount, and [client] got it in [timeframe, e.g. 14 days]: [metric] went from [before] to [after].

Open to a 15-min call [day] at [time]?

— [Your name], [Your company]

FOLLOW-UP (day 3): Hi [Name] — just floating this back up. If [result] matters for [Company] this quarter, reply "yes" and I'll send two times. If not, "no" is fine — I'll stop here.

Fill the [brackets], delete the e.g. examples, send."""


def main():
    assert 1 <= len(FORMULA) <= 1000, "formula must be 1-1000 characters"
    assert FORMULA.strip(), "formula must not be only whitespace"
    # Structural guards: the written output must contain all four parts
    # of the formula, or the file is useless to a sales team.
    for part in ("SUBJECTS", "Hi [Name]", "Open to a 15-min call",
                 "FOLLOW-UP"):
        assert part in FORMULA, f"formula is missing its {part!r} part"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    assert os.path.getsize("/output/entry.txt") == len(
        FORMULA.encode("utf-8")
    ), "output file size does not match the formula bytes"


if __name__ == "__main__":
    main()
