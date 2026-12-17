#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Luxury Vanilla-Coffee Room Scent Recipe — make.fun entry.

Writes a reproducible room-scent recipe from ordinary kitchen
ingredients, inside the 1-800 character gate. Room scent only:
nothing for skin, no flammable solvents. Standard library only.
"""

import os
from pathlib import Path

# Winner of an 8-candidate duel (see CANDIDATES.md): simmer-pot
# method needs no oils or solvents, quantities are exact, and
# the re-simmer step makes the scent last beyond one boil.
ENTRY = (
    "Luxury Vanilla-Coffee Room Scent\n"
    "Simmer in a small pan: 500 ml water, 3 tbsp coarsely ground "
    "coffee, 1 split vanilla pod (or 2 tsp vanilla sugar), 1 "
    "cinnamon stick, and 2 strips of orange peel. Keep at the "
    "gentlest simmer, never a rolling boil, for 10 minutes, then "
    "turn off the heat and let the steam carry the scent. Top up "
    "with hot water and re-simmer for 5 minutes whenever the "
    "aroma fades; replace everything after 2 days. The result: "
    "warm cafe coffee softened by creamy vanilla, with a quiet "
    "hint of spice and citrus. Room scent only - do not apply "
    "to skin or drink."
)
MAX_CHARS = 800


def validate(text: str) -> None:
    """Enforce the gate, exact quantities, and the safety lines."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate violated: {len(text)} chars")
    for part in ("500 ml", "3 tbsp", "vanilla", "10 minutes",
                 "Room scent only", "do not apply to skin"):
        if part not in text:
            raise ValueError(f"recipe missing required part: {part}")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8").strip() != ENTRY:
        raise RuntimeError("round-trip mismatch")
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {target}")


if __name__ == "__main__":
    main()
