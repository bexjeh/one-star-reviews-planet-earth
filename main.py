#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry writer.

Writes a single-line, one-star review of Planet Earth to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default: the current directory).

The review below is original work, written for this competition.
"""

import os

# Final: the Moon is drifting away — a concrete, checkable complaint
# (3.8 cm a year) with the Moon cast as the tenant moving out, an inversion
# of the landlord-heavy field. Beats the nitrogen draft: the turn
# ("No notice, no deposit back") lands harder and the figure is specific.
# Polished from the previous draft: "moving out at" reads smoother than
# "moving out" before the rate.
REVIEW = (
    "One star. The Moon is moving out at 3.8 cm a year and taking "
    "the tides with it. No notice, no deposit back."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
