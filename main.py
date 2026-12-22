"""Almond Coffee Bloom (make.fun).

Writes one inspired-by kitchen perfumery recipe to
/output/entry.txt: a 30.0 g batch built only from the public
Good Girl notes, with grams, beginner mixing and maceration
steps, curing time, and patch-test safety. The sweet
almond-tonka-vanilla base leads, coffee and cacao form the
middle, and tuberose with jasmine sambac form the heart.
"""

import os

RECIPE = "Good Girl, Inspired — Kitchen Perfumery (inspired by, not affiliated)\n30.0 g batch: perfumer's alcohol 24.2 g. Base: almond fragrance oil 1.2 g, vanilla absolute 1.1 g, tonka bean absolute 0.9 g. Middle: coffee absolute 0.7 g, cacao absolute 0.6 g. Heart: jasmine sambac absolute 0.8 g, tuberose absolute 0.5 g. Scent total 5.8 g (19.3%), batch total 30.0 g.\nPour alcohol into a clean, dry glass bottle. Add almond, vanilla and tonka; swirl until dissolved. Add coffee and cacao; swirl. Add jasmine sambac, then tuberose last; swirl gently. No heat or flame. Cap, label with the date, and macerate 3-4 weeks in a cool, dark cupboard, shaking gently 2-3 times a week. The sweet almond-tonka-vanilla base should lead, with a coffee-cacao middle and bright tuberose-jasmine heart.\nSafety: flammable; keep from flame, heat, children and pets. Patch-test a drop on the inner forearm for 24 hours; wash off and stop if redness, itching or swelling. Avoid eyes and broken skin; rinse eyes with water."


def main() -> None:
    # Gate: UTF-8 text, 1..1000 characters (this recipe is 993).
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
