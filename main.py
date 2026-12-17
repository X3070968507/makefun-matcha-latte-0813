"""A short iced matcha latte recipe written entirely in grams, with whisking and layering steps and one temperature tip."""
import os

ENTRY = 'Iced Matcha Latte (1 glass): Whisk 4g ceremonial matcha with 60g water at 80°C in a fast W motion until frothy and clump-free. Fill a glass with 120g ice, pour in 180g cold milk and 12g honey, stir once. Slowly pour the matcha over the back of a spoon so it layers green on white. Tip: above 85°C matcha turns bitter; 80°C keeps it sweet and vivid.'
LIMIT = 500


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    for token in ("4g ceremonial matcha", "60g water", "180g cold milk", "12g honey", "120g ice"):
        assert token in ENTRY, token
    assert "Whisk" in ENTRY and "layers green on white" in ENTRY and "Tip:" in ENTRY
    assert "80" in ENTRY and "85" in ENTRY  # the single temperature tip, with both numbers
    assert ENTRY.index("Whisk") < ENTRY.index("layers")  # whisk first, layer last
    assert ENTRY.count("Tip:") == 1  # exactly one temperature tip, per the brief
    for vague in (" ml", " cup", " tbsp", " tsp", " spoonful"):
        assert vague not in ENTRY.lower(), vague  # every quantity stays in grams
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, out)  # atomic: readers never see a half-written entry
    print(ENTRY)


if __name__ == "__main__":
    main()
