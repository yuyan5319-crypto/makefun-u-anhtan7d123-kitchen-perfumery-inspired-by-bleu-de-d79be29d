#!/usr/bin/env python3
"""Kitchen perfume recipe inspired by a blue citrus-woody style.

Writes one short recipe (1-800 characters) to /output/entry.txt.
The formula is kept as data so the gram weights can be checked
before anything is written: the oils plus the alcohol must add
up to the stated bottle size.
"""

import os
from pathlib import Path

# (note, grams, layer) -- essential oils only, weighed on a 0.1 g scale.
OILS = [
    ("lemon", 1.0, "top"),
    ("mint", 0.3, "top"),
    ("grapefruit", 0.8, "heart"),
    ("ginger", 0.4, "heart"),
    ("cedarwood", 0.9, "base"),
    ("sandalwood", 0.7, "base"),
    ("incense", 0.4, "base"),
]
ALCOHOL_G = 25.5          # perfumer's alcohol / 95% ethanol
BOTTLE_G = 30.0           # finished spray, about 15% fragrance oils


def layer_line(layer):
    parts = [f"{name} {grams:.1f} g" for name, grams, lay in OILS if lay == layer]
    return ", ".join(parts)


def build_recipe():
    oil_total = round(sum(grams for _, grams, _ in OILS), 1)
    assert abs(oil_total + ALCOHOL_G - BOTTLE_G) < 1e-9, "weights must add up"
    for layer in ("top", "heart", "base"):
        assert any(lay == layer for _, _, lay in OILS), f"missing {layer} layer"

    layer_total = {
        layer: round(sum(g for _, g, lay in OILS if lay == layer), 1)
        for layer in ("top", "heart", "base")
    }
    lines = [
        "Blue Citrus-Wood Perfume (inspired-by, homemade)",
        f"Makes {BOTTLE_G:.0f} g spray (15% oils): {oil_total:.1f} g oils + "
        f"{ALCOHOL_G:.1f} g perfumer's alcohol (95% ethanol).",
        f"Top {layer_total['top']:.1f} g: {layer_line('top')}. "
        f"Heart {layer_total['heart']:.1f} g: {layer_line('heart')}.",
        f"Base {layer_total['base']:.1f} g: {layer_line('base')}.",
        "1. On a 0.1 g scale, weigh base oils into a clean dark bottle, "
        "then heart oils, lemon and mint last.",
        "2. Add alcohol, cap, shake 30 seconds until clear; label date.",
        "3. Macerate 14 days in a cool dark cupboard, shaking daily "
        "the first week; rest 2 days, decant to a spray bottle. "
        "Store away from heat and sun.",
        "Safety: patch-test first - dab diluted spray on inner elbow, "
        "wait 24 hours, skip if it itches/reddens. Use FCF lemon or "
        "keep sprayed skin out of sun 12 hours; avoid eyes/flames.",
    ]
    return "\n".join(lines) + "\n"


def check(text):
    """Gate check: UTF-8 text, 1-800 characters, not only whitespace."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters, gate is 1-800"
    for note, _, _ in OILS:
        assert note in text, f"public note {note} missing from recipe"
    assert "patch-test" in text and "Macerate" in text
    text.encode("utf-8")  # raises if not encodable
    return len(text)


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main():
    text = build_recipe()
    count = check(text)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    read_back = path.read_text(encoding="utf-8")
    assert read_back == text, "written entry does not match recipe"
    assert check(read_back) == count
    print(f"wrote {path} ({count} characters, gate 1-800)")


if __name__ == "__main__":
    main()
