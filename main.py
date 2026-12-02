#!/usr/bin/env python3
"""Write the Midnight Toast recipe entry to /output/entry.txt.

Deterministic, standard library only. No network, no randomness.
"""

import os

ENTRY = """Midnight Honey-Butter Cinnamon Toast

One thick slice of white bread. Butter it generously with 1 tbsp salted butter, right to the edges. Drizzle 1 tsp honey over the top, then dust with 1/2 tsp cinnamon and 1 tsp brown sugar.

Slide it under a hot grill for 2 minutes, until the edges turn golden and the sugar melts into a crackling caramel glaze. The butter soaks into the crumb, the honey bubbles at the corners, and the cinnamon smells like a bakery at midnight.

Eat it hot, straight off the tray, fingers first. Five minutes, one slice, zero washing up."""


def main() -> None:
    # Gate: the entry must be 1-600 characters of non-whitespace UTF-8 text.
    if not 1 <= len(ENTRY) <= 600 or not ENTRY.strip():
        raise SystemExit("entry outside the 1-600 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
