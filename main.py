# Almond Coffee Bloom -- a kitchen perfumery entry for make.fun.
# The program below emits a single inspired-by recipe, unchanged,
# built only from the seven public notes named in the brief.
# Sweet almond, vanilla and tonka carry the base; coffee and
# cacao sit in the middle; jasmine sambac and tuberose bloom
# on top.  Grams, mixing order, maceration and patch-test
# safety are all inside the 993 characters that get written.

from pathlib import Path

TITLE_LINE = "Good Girl, Inspired — Kitchen Perfumery (inspired by, not affiliated)"
FORMULA_LINE = "30.0 g batch: perfumer's alcohol 24.2 g. Base: almond fragrance oil 1.2 g, vanilla absolute 1.1 g, tonka bean absolute 0.9 g. Middle: coffee absolute 0.7 g, cacao absolute 0.6 g. Heart: jasmine sambac absolute 0.8 g, tuberose absolute 0.5 g. Scent total 5.8 g (19.3%), batch total 30.0 g."
METHOD_LINE = "Pour alcohol into a clean, dry glass bottle. Add almond, vanilla and tonka; swirl until dissolved. Add coffee and cacao; swirl. Add jasmine sambac, then tuberose last; swirl gently. No heat or flame. Cap, label with the date, and macerate 3-4 weeks in a cool, dark cupboard, shaking gently 2-3 times a week. The sweet almond-tonka-vanilla base should lead, with a coffee-cacao middle and bright tuberose-jasmine heart."
SAFETY_LINE = "Safety: flammable; keep from flame, heat, children and pets. Patch-test a drop on the inner forearm for 24 hours; wash off and stop if redness, itching or swelling. Avoid eyes and broken skin; rinse eyes with water."

RECIPE_TEXT = "\n".join([TITLE_LINE, FORMULA_LINE, METHOD_LINE, SAFETY_LINE])


def emit_recipe() -> str:
    """Write the recipe where the scorer reads it, and return it."""
    if not 1 <= len(RECIPE_TEXT) <= 1000:
        raise ValueError(f"recipe length {len(RECIPE_TEXT)} outside 1..1000")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(RECIPE_TEXT, encoding="utf-8")
    return RECIPE_TEXT


# Running this file both saves /output/entry.txt for the judge
# and echoes the same 993 characters to stdout for a human check.
if __name__ == "__main__":
    print(emit_recipe())
