#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

Brief: one midnight pantry rescue recipe card, a real late-night
dish from what is already in the cupboard, 600 to 950 characters
across several lines: ingredients, exact ratios, step-by-step
method and one pro tip, followable without a trip to the shop.
Hand-written 2026-12-17; length verified locally (763 chars).
"""
import os
from pathlib import Path

TEXT = """MIDNIGHT GARLIC-CHILI NOODLES (serves 1, 10 minutes)
Ingredients: instant noodles 85 g (discard flavour packet), garlic 3 cloves sliced, neutral oil 30 g, soy sauce 15 g, sugar 5 g, chili flakes 2 g, vinegar 5 g, frozen peas 60 g, egg 1.
Method:
1. Boil noodles 2 minutes in 500 g water; add peas for the last 60 seconds. Save 60 g cooking water, drain.
2. Warm oil on low heat, fry garlic slices until pale gold, about 90 seconds. Off the heat stir in chili flakes.
3. Add soy, sugar, vinegar and saved water to the pan; toss noodles through until glossy, 30 seconds.
4. Fry or soft-boil the egg and lay it on top; break the yolk over the noodles.
Pro tip: garlic goes bitter fast - pull the pan off the heat while it is still blond, it keeps cooking in the oil."""


def check_card(text):
    # Brief bounds: 600-950 characters, ingredients, method, pro tip.
    assert 600 <= len(text) <= 950, len(text)
    assert "Ingredients:" in text
    assert "Method:" in text
    assert "Pro tip:" in text
    assert "85 g" in text  # noodle weight, exact ratio
    assert "60 g cooking water" in text
    return text


def main():
    check_card(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # midnight, sorted


if __name__ == "__main__":
    main()
