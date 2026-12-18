"""Kitchen Perfumery entry: inspired-by Black Opium recipe.

Writes one short recipe text to /output/entry.txt for the grader.
The proportions below make a 30.0 g batch at roughly 15% fragrance
concentrate, a strength a beginner can weigh on a 0.1 g kitchen scale.
"""

import os

RECIPE_LINES = [
    "Inspired-by Black Opium, beginner 30g batch (~15% EDP, not an official dupe).",
    "Weigh (0.1g scale): perfumer's alcohol 190 proof 25.5g; vanilla absolute 1.0g;",
    "coffee absolute 0.8g; jasmine absolute 0.6g; orange blossom absolute 0.5g;",
    "pear accord (cosmetic-grade) 0.5g; patchouli essential oil 0.5g;",
    "cedarwood essential oil 0.4g; pink pepper essential oil 0.2g. Total 30.0g.",
]

RECIPE_LINES += [
    "1) In a clean glass bottle add heaviest first: vanilla, coffee, patchouli,",
    "cedar, jasmine, orange blossom, pear, pink pepper. Swirl 1 minute.",
    "2) Add the alcohol, cap, shake 30 seconds until clear. If cloudy,",
    "rest 24 hours and shake again.",
    "3) Macerate dark and cool 3 weeks: shake daily in week 1, then twice",
    "weekly. Rest 3 more days, coffee-filter any sediment, use an amber spray.",
    "Safety: patch-test 1 spray on inner elbow, wait 24h; stop if red/itchy.",
    "Keep from eyes, broken skin, flames, heat, children. Follow supplier and",
    "IFRA limits; use less if any is lower. Personal use; never sell as",
    "Black Opium.",
]


def entry_text() -> str:
    """Join the recipe lines; the gate allows 1 to 1000 characters."""
    text = "\n".join(RECIPE_LINES) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main() -> None:
    text = entry_text()
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local fallback only; the grader provides a writable /output.
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
