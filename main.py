"""Iced matcha latte entry.

Grams first, then whisking and layering, with the one tip
that matters: cold milk, warm-not-hot water for the matcha.
"""

import os

TEXT = """Iced Matcha Latte (350 ml glass)
4 g ceremonial matcha, 40 g water at 75°C, 180 g cold whole milk, 12 g honey or sugar syrup, 120 g ice.
1. Sift matcha into a bowl; add water and whisk in a fast W motion 20 seconds until glossy foam forms, no lumps.
2. Stir sweetener into the warm matcha so it dissolves fully.
3. Fill the glass with ice, pour in milk, then pour matcha slowly over the back of a spoon for clean layers.
Tip: water hotter than 80°C turns matcha bitter and dull; 75°C keeps it sweet, bright green and smooth. Stir before drinking."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
