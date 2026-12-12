"""Home Baccarat Rouge 540 recipe: writes the entry text to /output/entry.txt."""

import os

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

RECIPE = (
    "Home Baccarat Rouge 540 \u2014 an inspired-by blend, not the commercial formula.\n"
    "\n"
    "Buy from a perfumer supplier: saffron and jasmine absolutes, "
    "amberwood accord, ambergris tincture 3%, fir balsam, cedarwood, ethyl maltol 10% (sugar cane), "
    "ambroxan 10%, oakmoss absolute 10%, perfumer's alcohol.\n"
    "\n"
    "Concentrate \u2014 2.0 ml total, in an amber bottle: ambroxan 10% 0.60 ml, fir balsam 0.30 ml, "
    "cedarwood 0.25 ml, amberwood 0.25 ml, ethyl maltol 10% 0.20 ml, jasmine 0.15 ml, ambergris tincture "
    "0.15 ml, saffron 0.05 ml, oakmoss 10% 0.05 ml. Add in that order, swirling between drops.\n"

    "\n"
    "Dilute to 20% eau de parfum: add 8.0 ml perfumer's alcohol for 10 ml total. Macerate "
    "4 weeks in a cool dark cupboard, shaking twice a week.\n"
    "\n"
    "Wear: 2 sprays on pulse points; it opens saffron-jasmine, then settles into amberwood "
    "and balsam. Ready when the alcohol sharpness is gone and the dry-down smells sweet, woody "
    "and airy. Store cool and dark, use within 12 months, patch-test first \u2014 $300 sparkle "
    "for about $8 a bottle."
)

assert 1 <= len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} chars, limit {MAX_CHARS}"
assert RECIPE.strip(), "recipe must not be only whitespace"


def write_entry(path=OUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    return len(RECIPE)


def main():
    n = write_entry()
    print(RECIPE)
    print(f"\n[{n} characters written to {OUT_PATH}]")


if __name__ == "__main__":
    main()
