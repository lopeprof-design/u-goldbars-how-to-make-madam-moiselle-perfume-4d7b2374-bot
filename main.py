#!/usr/bin/env python3
"""Madam Moiselle perfume, inspired-by DIY recipe.

Writes one short recipe (1-280 characters) to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no input files.
"""

import os

RECIPE = (
    "Madam Moiselle 30ml. "
    "Top 20 drops: orange, mandarin, bergamot, orange blossom. "
    "Heart 14: Turkish rose, jasmine, ylang-ylang, mimosa. "
    "Base 10: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate in alcohol 4 weeks; filter. "
    "Patch-test; never ingest; keep off flame."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = RECIPE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"recipe is {len(text)} chars, gate needs 1-280")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("recipe must be a single trimmed line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
