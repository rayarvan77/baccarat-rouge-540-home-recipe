"""Baccarat Rouge 540 - Write the Home Recipe.

Writes one short DIY recipe (an original inspired-by blend built from the
public notes) to /output/entry.txt. Deterministic, Python 3.13 stdlib only.
"""

import os

RECIPE = """Baccarat Rouge 540 - Home Recipe (inspired-by, 10 ml EDP, 20%)

YOU NEED - from a perfumery supplier (Perfumer's Apprentice, Creating Perfumes, Eden Botanicals; in Indonesia, Tokopedia/Shopee sellers): saffron absolute 3 drops; jasmine absolute 6; amberwood accord 8; ambroxan 10% dilution 6; fir balsam absolute 5; cedarwood Virginia 6; ethyl maltol 10% (sugar-cane sweetness) 3; oakmoss absolute 3; perfumer's alcohol 8 ml; 10 ml amber spray bottle.

BLEND - base first, then heart, then top: oakmoss, cedar, fir balsam, ethyl maltol; then amberwood, ambroxan; then saffron, jasmine. Swirl, add the alcohol, cap, shake 30 seconds.

MACERATE - cool and dark, 4 weeks; shake weekly. The saffron-amber spine needs the full month: ready when the sharp alcohol edge is gone and the scent smells round, sweet and woody.

WEAR - 2 sprays on pulse points (wrists, neck); lasts 8-12 hours. Patch-test first; too sweet? Cut ethyl maltol to 2 drops next batch. Store cool and dark; use within 12 months."""

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    # Self-check: every public note from the brief must appear in the recipe.
    for note in ("saffron", "jasmine", "amberwood", "ambroxan",
                 "fir balsam", "cedar", "ethyl maltol", "oakmoss"):
        assert note in text.lower(), f"missing public note: {note}"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip guard: the written file must read back byte-identical UTF-8.
    with open(OUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == text, "round-trip mismatch"
    print(text, end="")
    print(f"[entry: {len(text)} chars -> {OUT_PATH}]")


if __name__ == "__main__":
    main()
