"""Baccarat Rouge 540 inspired-by home recipe (max 1000 chars)."""
import os

TEXT = """Golden Hour (inspired-by, from public notes only)
Buy fragrance oils/accords online: saffron, jasmine, amberwood, ambroxan, cedarwood, fir balsam, oakmoss, ethyl maltol (sugar-cotton note).
Blend in a glass vial, base first (drops): ambroxan 30, amberwood 20, cedarwood 8, fir balsam 5, oakmoss 3, ethyl maltol 10% solution 12. Then heart/top: jasmine 10, saffron 6. Swirl gently; rest 48h.
Dilute to ~18%: add the ~2.8ml concentrate to 12ml perfumer's alcohol in a 15ml spray bottle. Macerate 3-4 weeks in a dark drawer, shaking twice a week; the saffron-jasmine sparkle settles into warm amber-wood sweetness.
Wear: 2 sprays max (neck/wrist) — it projects hard and lasts 8+ hours. Patch-test first, avoid broken skin, store cool and dark. An original homage, not the commercial formula."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
