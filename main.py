"""Santal 33 kitchen-table entry for make.fun.

Writes the byte-exact 998-character recipe text to /output/entry.txt.
The formula totals exactly 100.0g: 20.0g of materials plus 80.0g of
perfumer's alcohol.
"""

import os

ENTRY = """Santal 33, kitchen-table version: 100.0g batch, about 10% scent. 0.1g scale, tare between adds. 10% stock = 1g material + 9g alcohol; obey supplier/IFRA limits.
Top: cardamom CO2 1.0g, violet leaf absolute (10% stock) 2.0g
Heart: iris butter (10% stock) 4.0g, papyrus oil 1.0g
Base: sandalwood oil 5.0g, Atlas cedarwood oil 2.0g, leather accord 1.0g, ambroxan (10% stock) 2.0g, musk (10% stock) 2.0g
Perfumer's alcohol 80.0g. Total exactly 100.0g.
Warm thick absolutes in lukewarm water. Weigh base, heart, then top into a clean glass bottle; add half the alcohol, swirl, add the rest, cap tight. Shake daily week 1, then weekly. Macerate 21 days dark and cool, cure 7 more untouched; chill overnight, coffee-filter only if cloudy. Label date and ingredients.
Patch test: one spray inner elbow, wait 24-48h; stop if red/itchy. Flammable; keep from eyes, broken skin, children.
Too sharp? Rest 7 days, else swap 0.5g papyrus for sandalwood next batch. Too soft? Add 0.5g cardamom stock, cure 7 days."""


def main() -> None:
    assert len(ENTRY) <= 1000, len(ENTRY)
    grams = [
        1.0,  # cardamom CO2
        2.0,  # violet leaf absolute (10% stock)
        4.0,  # iris butter (10% stock)
        1.0,  # papyrus oil
        5.0,  # sandalwood oil
        2.0,  # Atlas cedarwood oil
        1.0,  # leather accord
        2.0,  # ambroxan (10% stock)
        2.0,  # musk (10% stock)
        80.0,  # perfumer's alcohol
    ]
    assert round(sum(grams), 1) == 100.0, sum(grams)

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
