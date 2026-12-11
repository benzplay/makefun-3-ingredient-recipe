#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader gate:
UTF-8 text of 1 to 160 characters) and prints it. Stdlib only.

Why this line:
Exactly three ingredients: cabbage, miso, butter. The trick is
technique, not a fourth ingredient: a dry ripping-hot pan chars
the wedges like a steak, miso butter bastes them glossy, and the
rest keeps them silky. Cheap cabbage, fine-dining result.
Revision after the gate test: measured 156 of 160 characters
locally, entry.txt matched exactly, so the line ships as written.
Second revision: no lemon, no flaky salt — tempting, but either
one would quietly become a fourth ingredient in the pan.
"""

import os

LINE = 'Char thick cabbage wedges in a dry, ripping-hot pan until the edges blacken, then baste with miso butter and rest 2 minutes: smoky, silky, steakhouse-sweet.'
assert 1 <= len(LINE) <= 160, len(LINE)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
