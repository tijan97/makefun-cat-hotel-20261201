"""Write the cat-hotel review entry to the output directory.

Stdlib only. The entry is a single line, 1-159 characters, in a cat's
voice reviewing its human as if rating a hotel stay.
"""

import os

ENTRY = (
    "One star: the spa is a bath, the concierge books vet visits, "
    "and checkout comes with a carrier \u2014 but the heated towel (his lap) "
    "nearly saved the stay."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
