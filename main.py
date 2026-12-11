#!/usr/bin/env python3
"""Three ingredients, steakhouse manners, for make.fun.

Cabbage is the cheapest thing in the shop that can take a hard
char without falling apart, so it gets treated like a steak:
dry pan, no oil to steam it, edges blackened before anything
wet touches it. Miso folded into butter then does the basting,
salty and glossy, and a short rest keeps the centre silky.
Nothing else is allowed in — a squeeze of lemon would be a
fourth ingredient in a garnish costume. The gate is 160
characters; the recipe below uses 156 of them.
"""

import os
from pathlib import Path

RECIPE = 'Char thick cabbage wedges in a dry, ripping-hot pan until the edges blacken, then baste with miso butter and rest 2 minutes: smoky, silky, steakhouse-sweet.'
assert 1 <= len(RECIPE) <= 160


def serve() -> Path:
    kitchen = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    kitchen.mkdir(parents=True, exist_ok=True)
    plate = kitchen / "entry.txt"
    plate.write_text(RECIPE + "\n", encoding="utf-8")
    plate.chmod(0o644)
    print(RECIPE)
    return plate


if __name__ == "__main__":
    serve()
