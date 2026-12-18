"""Kitchen Perfumery entry: a beginner Black Opium-inspired recipe.

Writes one recipe text (1-1000 UTF-8 characters) to /output/entry.txt.
The formula is a 100 g batch at 18% fragrance: 18 g of fragrance
materials in whole grams, plus 82 g of perfumer's alcohol.
"""

import os

ENTRY = """Midnight Espresso, a beginner Black Opium-inspired EDP: black coffee and vanilla first, jasmine and orange blossom heart, pear and pink pepper on top.
Need: 1g scale, whole grams only; dark bottle, pipettes, gloves, blotters.
100g batch, 18% fragrance. 1) Base: patchouli oil 1g, cedarwood oil 1g, vanilla absolute 5g, coffee CO2 extract 5g; swirl. 2) Heart: jasmine absolute 2g, orange blossom absolute 2g. 3) Top: pear accord 1g, pink pepper oil 1g. 4) Add 82g perfumer's alcohol (96% ethanol), cap, shake well. 18g + 82g = 100g total.
Macerate 21 days dark and cool; shake daily week 1, then weekly. Day-7 blotter check: coffee softening into vanilla. Next batch: too bitter, coffee 4g/vanilla 6g; too sweet, vanilla 4g/cedarwood 2g; flowers lost, jasmine 3g/coffee 4g. Roller: 15g blend in 85g jojoba = 100g.
Patch test: dab inside elbow, wait 24h, stop if red or itching. Flammable: keep from flame, eyes, children; never drink. Low jasmine/pink pepper (2g/1g) limits sensitisers."""


# Fragrance materials in whole grams, base -> heart -> top, exactly as the
# recipe text states them. The batch is 18 g fragrance + 82 g alcohol.
FRAGRANCE_GRAMS = {
    "patchouli oil": 1,
    "cedarwood oil": 1,
    "vanilla absolute": 5,
    "coffee CO2 extract": 5,
    "jasmine absolute": 2,
    "orange blossom absolute": 2,
    "pear accord": 1,
    "pink pepper oil": 1,
}
ALCOHOL_GRAMS = 82
BATCH_GRAMS = 100
MAX_CHARS = 1000


def validate(entry):
    """Fail loudly rather than write an entry the gate would refuse."""
    if not entry.strip():
        raise ValueError("entry is only white space")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    entry.encode("utf-8")  # the gate requires UTF-8 text
    fragrance = sum(FRAGRANCE_GRAMS.values())
    if fragrance + ALCOHOL_GRAMS != BATCH_GRAMS:
        raise ValueError(
            f"grams do not add up: {fragrance} + {ALCOHOL_GRAMS} != {BATCH_GRAMS}"
        )
    for material, grams in FRAGRANCE_GRAMS.items():
        if f"{material} {grams}g" not in entry:
            raise ValueError(f"recipe text is missing '{material} {grams}g'")


def output_path():
    """The grader reads /output/entry.txt; fall back to the cwd locally."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
