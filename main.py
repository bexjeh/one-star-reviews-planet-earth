#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry writer.

Writes a single-line, one-star review of Planet Earth to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default: the current directory).

The review below is original work, written for this competition.
"""

import os

# Revision (R2): keep the Moon fact, add two more specific complaints
# (three-beat: Moon leaving / 8 billion sleepless neighbors / landlord
# evicted the dinosaurs). Won a local head-to-head against the R1 entry:
# rubric 9/10 vs 5/10, wins on twist, three-beat and dark payoff, ties on
# specificity and voice. 152 chars, inside the 1-159 gate.
REVIEW = (
    "One star. The Moon is moving out at 3.8 cm a year, the neighbors "
    "(8 billion of them) never sleep, and the landlord evicted the "
    "dinosaurs without notice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
