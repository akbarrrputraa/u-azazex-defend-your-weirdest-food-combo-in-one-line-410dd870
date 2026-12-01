#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun bounty
u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.

Writes a single line of text (1-240 characters) to /output/entry.txt:
a proud, funny defense of a weird food combo.

Deterministic: the same line is written on every run.
"""

import os

LINE = (
    "Peanut butter and dill pickles on toast: salty, sweet, crunchy, "
    "creamy — four food groups in one bite, and everyone who calls it "
    "weird has simply never been brave enough to try it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, must be 1-240"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
