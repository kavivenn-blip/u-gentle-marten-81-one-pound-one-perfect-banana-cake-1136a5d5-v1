"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (one pound each of
flour, butter, sugar, eggs and very ripe bananas) to /output/entry.txt.

Deterministic: the same fixed text is written on every run.
No network, no dependencies beyond the Python standard library.
"""

import os

TEXT = (
    "One-Pound Banana Cake: 1 lb (454 g) each of flour, butter, sugar, "
    "eggs (about 9), very ripe bananas (4\u20135, black-speckled).\n"
    "1. Heat oven to 350\u00b0F (175\u00b0C). Butter and flour two 9-inch round pans.\n"
    "2. Beat butter and sugar 3 minutes until pale and fluffy; beat in eggs "
    "one at a time, then 1 tsp vanilla.\n"
    "3. Mash bananas with 1 tsp baking soda and 1/2 tsp salt; fold in flour "
    "in two additions \u2014 stop when streaks vanish.\n"
    "4. Bake 45\u201350 minutes until golden and springy, a skewer coming out "
    "with moist crumbs.\n"
    "5. Cool 10 minutes in pans, then turn out onto a rack.\n"
    "Variations: (1) Chocolate-walnut: fold in 100 g dark chocolate, 80 g "
    "toasted walnuts. (2) Brown-butter streusel: brown the butter; top with "
    "60 g flour, 60 g sugar, 40 g cold butter rubbed to crumbs.\n"
    "Tips: (1) Moist crumb: weigh bananas \u2014 under-ripe fruit dries the cake. "
    "(2) Even rise: room-temperature ingredients, rack centred, no peeking "
    "before 40 minutes. (3) Banana flavour: bananas blackened all over; "
    "a pinch of cinnamon lifts it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
