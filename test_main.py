"""Local checks for the cold brew recipe entry."""

from main import MAX_CHARS, build_recipe, check_recipe


def test_recipe_fits_cap_and_has_every_part():
    recipe = build_recipe()
    check_recipe(recipe)
    assert 1 <= len(recipe) <= MAX_CHARS
    for part in ("100g", "700g", "1:7", "extra-coarse", "18h", "1:2",
                 "jar", "Paper-filter", "bitterness"):
        assert part in recipe, part


if __name__ == "__main__":
    test_recipe_fits_cap_and_has_every_part()
    print("ok:", build_recipe())
