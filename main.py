#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive (max 160 chars)."""
import os

ENTRY = (
    "Boil spaghetti in barely enough water; toss off heat with butter, "
    "white miso and a splash of the starchy water until glossy, umami "
    "and restaurant-rich."
)


MAX_CHARS = 160


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
