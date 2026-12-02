#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a complete one-pack instant-noodle upgrade recipe to
/output/entry.txt: exact amounts, timed steps, two variations, three tips.
Stdlib only.
"""

import os

RECIPE = """SATAY-LIME BOWL - 1 PACK
1 pack instant noodles + its seasoning
BOOST: 1 tbsp (15g) peanut butter, juice 1/2 lime, 1 tsp chilli crisp, 1 tsp sesame oil
PROTEIN: 80g firm tofu, cubed; 1 large egg
VEG: 60g shredded carrot, 40g spinach, 2 spring onions
TOP: 1 tsp sesame seeds, lime wedge
1. Boil 500ml water, high heat. Add egg; boil 6.5 min. Lift out, cool, peel.
2. Reboil. Stir in seasoning, peanut butter, lime, chilli crisp, sesame oil, 30 sec.
3. Add noodles + tofu; cook 2 min. Add carrot; 1 min more.
4. Off heat, stir in spinach + spring onions; rest 1 min.
5. Bowl it up. Halve egg on top, scatter seeds, squeeze lime over.
VARIATIONS
A) Crunchy: 80g shredded rotisserie chicken not tofu; +1 tbsp crushed peanuts.
B) Green: 1 tbsp rice vinegar + 1 tsp honey not lime; 60g frozen peas not carrot.
TIPS
1. Undercook noodles 30 sec; they finish off heat.
2. Whisk peanut butter into a ladle of hot broth first - no clumps.
3. Serve at once; sitting makes noodles soggy."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
