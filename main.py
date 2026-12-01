"""Midnight Miso Butter Ramen -- one-pack instant noodle upgrade.

Writes the recipe to /output/entry.txt (UTF-8, 1-1000 characters).
Deterministic: the same bytes on every run. Standard library only.

Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty.
"""

from pathlib import Path

ENTRY = (
    "Midnight Miso Butter Ramen \u2014 one pack, levelled up.\n"
    "Broth boost: 1 tsp white miso, 1 tsp butter, 1 tsp soy sauce, "
    "1/2 tsp sesame oil, 1/4 tsp chilli flakes, 1 clove garlic, grated.\n"
    "Protein: 1 egg; 60 g sliced chicken thigh.\n"
    "Vegetables: 2 spring onions, sliced; 40 g spinach.\n"
    "Toppings: 1 tsp toasted sesame seeds; a squeeze of lime.\n"
)

ENTRY += (
    "1. Boil 500 ml water; add noodles, cook 2 min on medium-high. "
    "2. Stir in the seasoning sachet, miso, soy and garlic; simmer 1 min. "
    "3. Add chicken and spinach; cook 1 min. "
    "4. Crack in the egg, lid on, low heat 2 min until just set. "
    "5. Off the heat, stir in butter, sesame oil and chilli; "
    "top with spring onions, sesame and lime.\n"
    "Variations: (a) swap chicken for 80 g firm tofu + 1 tsp peanut butter; "
    "(b) swap miso for 1 tbsp gochujang for heat.\n"
    "Tips: 1. Pull the noodles a touch early \u2014 they finish in the hot broth. "
    "2. Add sesame oil off the heat so it stays fragrant. "
    "3. Eat at once: noodles drink broth fast and go soggy."
)


def main() -> None:
    """Write the recipe text to /output/entry.txt, creating /output."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
