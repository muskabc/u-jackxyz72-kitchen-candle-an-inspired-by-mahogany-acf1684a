#!/usr/bin/env python3
"""Write an original inspired-by Mahogany Teakwood candle recipe card.

The blend below is my own kitchen formulation built only from the public
notes (rich mahogany, black teakwood, dark oak, frosted lavender); it is
not, and does not claim to be, any proprietary formula.
"""

import os
import sys

RECIPE = """Mahogany Teakwood, Inspired-by Kitchen Candle (my original blend, public notes only)
One 220 ml jar candle, 70 mm wide.
Weigh: 170 g soy wax flakes; 17 g fragrance (10% of wax): 7 g rich mahogany oil, 5 g black teakwood oil, 3 g dark oak oil, 2 g frosted lavender oil, so woods lead and lavender is a cool lift. Wax + fragrance = 187 g fill. Wick: one CD-14 cotton wick, about 1 g with tab, sized for 70 mm; stick centred in the clean dry jar.
1. Melt wax in a jug in simmering water (double boiler, no direct flame) to 75 C, stirring occasionally.
2. Off heat, cool to 65 C, add all 17 g fragrance, stir slowly 2 minutes to bind evenly.
3. At 55-60 C pour slowly into jar, wick centred by a peg across the rim. Tap out bubbles, top up sinkholes, leave undisturbed overnight.
4. Cure 7-10 days, lid on, before first burn for true scent throw. Trim wick to 5 mm.
Safety: burn on a heatproof surface away from drafts, never unattended, max 4 hours, stop with 10 mm wax left.
"""

REQUIRED = (
    "mahogany",
    "teakwood",
    "dark oak",
    "frosted lavender",
    "170 g",
    "17 g",
    "wick",
    "75",
    "65",
    "pour",
    "cure",
    "never unattended",
)


def validate(text):
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    assert encoded.decode("utf-8") == text
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only whitespace"
    lowered = text.lower()
    for needle in REQUIRED:
        assert needle in lowered, f"missing required element: {needle}"
    # Amounts must add up: fragrance split and total fill.
    assert 7 + 5 + 3 + 2 == 17
    assert 170 + 17 == 187
    assert round(17 / 170 * 100) == 10


def main():
    validate(RECIPE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except FileExistsError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    # Write in place; never delete the output directory itself, which the
    # scorer may have pre-created under another owner.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"wrote {path}: {len(RECIPE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
