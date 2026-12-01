"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a weird food combination to
/output/entry.txt (1-199 characters, UTF-8).
"""

LINE = (
    "Peanut butter and pickles on toast: the brine cuts the richness, "
    "the crunch fights the cream, and somehow the sandwich ends up "
    "making more sense than most of my decisions."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"line is {len(text)} characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
