#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only.
Classic fast-food build in cooking order: toasted soft bun, thin
smashed 45g patty, American cheese melted on the flip, ketchup,
mustard, diced onion, two pickles, wrapped one minute to steam.
"""

import os

LINE = (
    "Toast a soft bun; smash a 45g beef patty thin, salt it, flip, "
    "melt American cheese on top; add ketchup, mustard, diced onion, "
    "two pickles, wrap 1 min."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE
for word in ("bun", "patty", "cheese", "pickles"):
    assert word in LINE, word


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
