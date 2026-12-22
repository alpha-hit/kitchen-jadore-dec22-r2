"""Kitchen Perfumery R2 polish: inspired-by J'adore (original blend).

R1 core kept: full 18-note pyramid, counted drops, base-to-top mixing,
tick-as-you-go counting, chill-then-dark maceration, patch-test safety.
Three original R2 variants drafted in-session:
A. Concentration-led: add exact alcohol weight and percentage math only.
   Rejected: precise, but dry; percentage shifts with dropper size.
B. Longevity-led: layer over unscented lotion, extra musk/vanilla.
   Rejected: warmer, yet blurs the bright pear-jasmine signature.
C. CHOSEN: jasmine-led 8:15:9 rebalance (32 drops) plus a 1 ml tester
   vial split off before maceration, so the main bottle stays sealed
   while you check days 3/7/14. Specific, practical, memorable twist.
"""
import os

TITLE = "Golden Hour Orchard II — Inspired-by J'adore, 10 ml"

# Each line stays short so the whole entry fits the 1-900 character limit.
LINES = [
    TITLE,
    "10 ml spray: 32 drops oils/accords (8:15:9) + 7 g perfumer's alcohol.",
    "Base 8: musk 3, vanilla 2, cedarwood 2, blackberry 1.",
    "Heart 15: jasmine 4, lily-of-the-valley 3, tuberose 2, freesia 2,",
    "rose 1, orchid 1, plum 1, violet 1.",
    "Top 9: pear 3, magnolia 2, melon 1, peach 1, mandarin 1, bergamot 1.",
    "Jasmine-led heart, pear sparkle on top.",
    "Method: alcohol in bottle; base, swirl 5 sec, heart, top last.",
    "Tick each drop on paper as you count.",
    "Twist: pour 1 ml into tester vial; seal + date main bottle.",
    "Macerate 14 days: 24 h chilled, then dark cupboard, shake daily.",
    "Sniff only tester on days 3, 7, 14 — main stays sealed.",
    "Safety: patch-test inside elbow, wait 24 h; skip if it itches/",
    "reddens. Keep from eyes, flames, broken skin.",
    "Pear-magnolia sparkle, jasmine bouquet, musky vanilla dry-down.",
    "Wear 2 sprays on pulse points, don't rub; 4-6 hours.",
]

ENTRY = "\n".join(LINES) + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
