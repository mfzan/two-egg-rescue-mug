#!/usr/bin/env python3
"""The 2-Egg Rescue Mug.

Writes one complete student-breakfast recipe to /output/entry.txt.
The recipe is a one-mug microwave breakfast: two eggs, cheddar and
cottage cheese, ready in about four minutes, with no pan, no hob and
nothing to wash except the mug itself.

The entry must stay inside the competition's gate: UTF-8 text of
1 to 1000 characters. The text below is 960 characters, verified by
running this program and counting what it writes.
"""

import os

ENTRY = """The 2-Egg Rescue Mug \u2014 4 minutes, one mug, ~28g protein

No hob, no pan, no washing-up: everything happens in the mug you eat from.

You need (serves 1):
- 2 large eggs
- 30 ml milk (2 tbsp)
- 30 g grated cheddar
- 60 g cottage cheese
- Pinch of salt and pepper

1. Crack the eggs into a large mug (at least 300 ml, so the eggs have room to puff up without spilling). Add the milk, salt and pepper, and beat with a fork until streak-free.
2. Stir in the cottage cheese and half the cheddar.
3. Microwave on high (800W) for 60 seconds. Stir well, scraping the sides.
4. Sprinkle the rest of the cheddar on top. Microwave 30\u201345 seconds more, until just set with a slight wobble.
5. Rest 1 minute, then eat straight from the mug with a spoon.

The cheddar melts into salty ribbons; the cottage cheese keeps it creamy, never rubbery.

Protein: ~28 g \u2014 2 eggs 12 g + cheddar 7.5 g + cottage cheese 7 g + milk 1 g. About $1.10, and the only thing to wash is the mug."""

OUTPUT_NAME = "entry.txt"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user, so the file must be
    # world-readable when this program exits.
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
