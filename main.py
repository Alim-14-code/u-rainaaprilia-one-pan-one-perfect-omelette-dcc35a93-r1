#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — R1 entry.

Writes a single complete omelette recipe (plain text, <=1000 chars)
to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = """Brown-Butter Miso Omelette with Corn, Cheddar & Sambal Matah

Serves 1: 3 large eggs, 1 tsp white miso, 1 tbsp milk, 15g butter, 40g smoked cheddar (grated), 3 tbsp charred corn, 1 tbsp sambal matah, salt, pepper, 1 spring onion (sliced).

1. Whisk eggs, miso, milk and salt 30 sec until smooth.
2. Melt butter in a 20cm non-stick pan on medium heat, 1 min, until foamy and nutty brown.
3. Pour in eggs. Stir gently 20 sec, then leave untouched 40 sec on medium-low.
4. Scatter cheddar, corn and sambal over one half. Fold; cook 30 sec more.
5. Slide onto a warm plate, top with spring onion, rest 1 min.

Variations: (1) Mushroom & thyme: swap corn+cheddar for 50g mushrooms fried 3 min in butter. (2) Smoked salmon: swap sambal for 30g salmon + lemon juice, added after folding.

Tips: (1) Cold eggs set slower and stay custardy. (2) Take the pan off 10 sec before it looks done; it finishes in its own heat. (3) A browned top means the heat was too high: use medium-low and fold sooner next time."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
