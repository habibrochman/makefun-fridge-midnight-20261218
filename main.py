"""One Line: The Fridge at Midnight.

Magnet letters are absent from a 98-line field sample saturated with
raccoon metaphors, condiments-only shelves and reopening the fridge
until cake appears. Here the fridge itself spells the healthy order
and gets negotiated down in four words. Gate: one sentence, at most
280 characters (this line: 109).
"""

import os

LINE = (
    "At midnight I opened the fridge and the magnet letters spelled "
    "EAT THE SALAD; I negotiated them down to CAKE."
)

assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("CAKE.")
assert "magnet letters" in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
