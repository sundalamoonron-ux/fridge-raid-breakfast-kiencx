"""Fridge Raid Breakfast entry.

Writes one 10-minute, high-protein student breakfast recipe to
/output/entry.txt. One pan, one hob, ingredients from a basic fridge.
"""

import os

RECIPE = """FRIDGE-RAID SUNRISE SCRAMBLE
The 10-minute, one-pan breakfast that turns fridge leftovers into fuel.

Serves 1. ~26 g protein.

You need:
- 2 large eggs
- 1 slice of bread
- 100 g frozen mixed veg (peas, sweetcorn, carrot)
- 30 g grated cheddar
- 1 tsp butter or oil
- Salt, black pepper, chilli flakes

Method:
1. Toast the bread. Melt the butter in a pan over medium heat.
2. Tip in the frozen veg and fry for 2 minutes until hot and steaming, with no puddles left.
3. Beat the eggs with a pinch of salt and pepper, then pour over the veg.
4. Stir slowly for 2 minutes until just set and creamy, then fold in the cheddar until melted.
5. Pile the scramble onto the toast, shower with chilli flakes, and eat it while it is hot.

Protein per serving: ~26 g (eggs 12 g, cheddar 8 g, bread 4 g, veg 2 g). One pan, one plate, ten minutes - and the only washing-up is the pan."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Self-check: the gate needs UTF-8 text of 1-1000 characters.
    assert 1 <= len(RECIPE) <= 1000, "entry.txt out of gate range"
    print(f"Wrote {OUTPUT_PATH} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
