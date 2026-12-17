"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one home cold brew concentrate recipe (at most 180 characters)
to /output/entry.txt. The recipe is assembled from checked parts so the
grams, grind cue, steep time, dilution ratio and anti-bitterness secret
are all present before anything is written.
"""

import os

MAX_CHARS = 180

# Concentrate strength: 100 g coffee to 700 g water is a 1:7 brew ratio,
# strong enough that a 1:2 dilution lands near a normal drinking strength.
COFFEE_G = 100
WATER_G = 700
STEEP_HOURS = 18
DILUTION = "1:2"


def build_recipe() -> str:
    """Assemble the recipe in brewing order, numbers first."""
    brew_ratio = f"1:{WATER_G // COFFEE_G}"
    parts = [
        f"{COFFEE_G}g extra-coarse coffee + {WATER_G}g cold water ({brew_ratio}) in jar.",
        f"Stir 10s, cover, fridge-steep {STEEP_HOURS}h.",
        "Paper-filter; never squeeze grounds—it causes bitterness.",
        f"Dilute {DILUTION} with water/milk.",
    ]
    return " ".join(parts)


def check_recipe(text: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, cap is {MAX_CHARS}")
    for needle in (f"{COFFEE_G}g", f"{WATER_G}g", f"{STEEP_HOURS}h", DILUTION):
        if needle not in text:
            raise ValueError(f"recipe is missing {needle!r}")


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    recipe = build_recipe()
    check_recipe(recipe)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(recipe)
    print(f"wrote {len(recipe)} chars to {path}: {recipe}")


if __name__ == "__main__":
    main()
