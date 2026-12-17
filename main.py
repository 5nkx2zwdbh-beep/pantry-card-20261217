#!/usr/bin/env python3
"""Midnight pantry rescue recipe card, 600-950 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'MIDNIGHT GARLIC-CHILI NOODLES (serves 1, 10 minutes)\nIngredients: instant noodles 85 g (discard flavour packet), garlic 3 cloves sliced, neutral oil 30 g, soy sauce 15 g, sugar 5 g, chili flakes 2 g, vinegar 5 g, frozen peas 60 g, egg 1.\nMethod:\n1. Boil noodles 2 minutes in 500 g water; add peas for the last 60 seconds. Save 60 g cooking water, drain.\n2. Warm oil on low heat, fry garlic slices until pale gold, about 90 seconds. Off the heat stir in chili flakes.\n3. Add soy, sugar, vinegar and saved water to the pan; toss noodles through until glossy, 30 seconds.\n4. Fry or soft-boil the egg and lay it on top; break the yolk over the noodles.\nPro tip: garlic goes bitter fast - pull the pan off the heat while it is still blond, it keeps cooking in the oil.'


def main():
    assert 600 <= len(TEXT) <= 950, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
