"""One Pound, One Perfect Banana Cake.

Entrypoint for the make.fun competition
u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

Writes the recipe text to /output/entry.txt. Standard library only,
no network access, deterministic output.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (8-9, shelled, beaten) and very ripe bananas, mashed. Plus 1 tsp baking soda, 1 tsp vanilla, pinch of salt.

Heat oven to 175°C (350°F). Grease and line a 23 cm tin. Cream butter and sugar 4 min until pale. Beat in eggs one at a time, then vanilla and banana. Sift in flour, soda and salt; fold gently until streaks just vanish. Pour in and level. Bake 55-65 min until golden, springy, skewer clean. Cool 10 min in the tin, then on a rack.

Tender moist crumb, golden crust, caramelised banana aroma.

VARIATIONS: 1) Brown-butter walnut: brown the butter; top with toasted walnuts and brown sugar. 2) Chocolate swirl: swirl 2 tbsp cocoa paste through the batter for a marble loaf.

TIPS: 1) Use black-speckled bananas: riper means stronger flavour. 2) Never overmix once flour is in; stop when streaks vanish, or the cake turns tough. 3) Don't open the oven before 50 min; test with a skewer at 55 min."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
