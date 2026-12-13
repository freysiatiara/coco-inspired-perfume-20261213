import os

ENTRY = """Sunlit Lychee Roller — my inspired-by Coco Mademoiselle take (not a copy).
Need: 15ml roller bottle, jojoba oil, a toothpick, mini fragrance oils: Sicilian orange, bergamot, May rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk.
1. Fill bottle almost full with jojoba (about 3 tsp).
2. Base first: vanilla 2 drops, white musk 2, plus just 1 toothpick-dip each of patchouli and vetiver — they are loud.
3. Heart: lychee 2 drops (the juicy bridge), May rose 1, jasmine 1.
4. Top last, so it stays bright: Sicilian orange 2 drops, bergamot 1.
5. Cap, roll between palms 1 minute, rest 30 minutes, shake again. Patch-test first; dab on wrists, not broken skin.
Smells: sparkling citrus first, rosy lychee-jasmine middle, soft vanilla-musk warmth underneath.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
