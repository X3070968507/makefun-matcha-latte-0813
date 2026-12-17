"""A short iced matcha latte recipe written entirely in grams, with whisking and layering steps and one temperature tip."""
import os

ENTRY = 'Iced matcha latte: whisk 4g ceremonial matcha with 60g hot water until frothy. Fill a glass with ice, add 180g cold milk and 12g honey, then pour the matcha on top so it layers. Tip: do not use boiling water or the matcha turns bitter.'
LIMIT = 500


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert "matcha" in ENTRY.lower() and "g " in ENTRY
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
