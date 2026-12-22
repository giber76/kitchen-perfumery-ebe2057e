"""Kitchen Perfumery entry: writes the recipe text to /output/entry.txt."""

import os

ENTRY = """Golden Hour — 10 ml inspired-by blend, not the original formula

In a clean 10 ml spray bottle put 7 ml perfumer's alcohol, then fragrance oils in these drops:
Base: musk 6, vanilla 4, cedar 3, blackberry 2.
Heart: jasmine 6, lily-of-the-valley 4, tuberose 3, freesia 3, rose 3, orchid 2, plum 2, violet 2.
Top: pear 4, melon 3, magnolia 3, peach 3, mandarin 4, bergamot 4.

Add the base drops to the alcohol and swirl. Stir in the heart drops next, so the white flowers bloom over the musk. Finish with the top drops, cap, and shake for ten seconds.

Rest in a cool, dark cupboard for two weeks, shaking daily in week one. It opens bright and fruity, turns creamy-floral, then settles soft and warm — cedar and blackberry keep the vanilla from turning syrupy. Patch-test one spray inside your elbow and wait 24 hours; skip it if it itches or reddens, and keep it from eyes and broken skin."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
