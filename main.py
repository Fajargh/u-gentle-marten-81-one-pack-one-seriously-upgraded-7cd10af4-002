"""Midnight Miso Butter Ramen -- a one-pack noodle bowl, levelled up.

Prints the recipe to /output/entry.txt (UTF-8, 1-1000 characters).
Same bytes on every run. Standard library only, nothing to install.

Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty.
"""

from pathlib import Path

ENTRY = (
    "Midnight Miso Butter Ramen \u2014 one pack, taken up a notch.\n"
    "Broth: 1 tsp white miso, 1 tsp butter, 1 tsp soy, "
    "1/2 tsp sesame oil, 1/4 tsp chilli flakes, 1 clove garlic, grated.\n"
    "Protein: 1 egg; 60 g chicken thigh, sliced thin.\n"
    "Veg: 2 spring onions, sliced; 40 g spinach.\n"
    "Top: 1 tsp toasted sesame seeds; a squeeze of lime.\n"
)

ENTRY += (
    "1. Get 500 ml water boiling hard; cook the noodles 2 min, medium-high. "
    "2. Whisk miso into a ladle of broth, stir in with sachet, soy and garlic; "
    "simmer 1 min. "
    "3. Lay the chicken in one layer with the spinach; cook 1 min. "
    "4. Crack the egg in, lid on, low heat 2 min till white sets, yolk runny. "
    "5. Off the heat, swirl in butter, sesame oil and chilli; "
    "top with onions, sesame, lime.\n"
    "Variations: (a) tofu 80 g + 1 tsp peanut butter for chicken; "
    "(b) 1 tbsp gochujang for miso, hotter and sweeter.\n"
    "Tips: 1. Fish the noodles out underdone \u2014 the hot broth finishes them. "
    "2. Keep sesame oil for off the heat, or its scent fades. "
    "3. Eat right away; noodles drink up broth and go soggy."
)


def main() -> None:
    """Write the recipe text to /output/entry.txt, creating /output."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
