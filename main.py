import os

ENTRY_TEXT = """Inside-Out Cheese-and-Egg Tortilla

Exactly 3 ingredients: 1 flour tortilla, 1 egg, 1/2 cup shredded cheddar or mozzarella.

1. Lay the tortilla in a dry nonstick pan on medium heat. Scatter half the cheese over it, crack the egg into the center, cover, and cook 2 minutes, until the white sets but the yolk stays runny.
2. Fold it in half. Scatter the rest of the cheese in the pan, press the folded tortilla onto it for 30 seconds until lacy and crisp, then flip once.

Eat over the plate: crisp cheese shell, gooey middle, yolk for sauce. One pan, 4 minutes, nothing else to wash."""


def validate(text):
    if not (1 <= len(text) <= 600):
        raise ValueError("entry text must be 1..600 characters")
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    for needle in ("Exactly 3 ingredients", "tortilla", "egg", "cheese"):
        if needle not in text:
            raise ValueError(f"entry text must contain {needle!r}")


def main():
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
