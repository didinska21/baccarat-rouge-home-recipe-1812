"""Baccarat Rouge 540 home recipe entry: 994 characters plus newline."""

import os

RECIPE_LINES = [
    "ROUGE BY WEIGHT — inspired-by 20g, 20% EDP, beginner scale, 4-week rest",
    "Scale 0.01g, amber bottle, cosmetic-grade materials from a perfumery supplier; pre-dilute saffron, ethyl maltol, oakmoss to 10% in perfumer's alcohol.",
    "Concentrate 4.0g: ambroxan 0.60g, jasmine absolute 0.55g, amberwood accord 1.05g, saffron 10% 0.70g, fir balsam 0.30g, cedarwood 0.25g, ambergris accord 0.25g, ethyl maltol 10% 0.20g, oakmoss 10% 0.10g. Saffron sparks, amberwood is the spine, balsam/cedar dry the base, sugar only glows.",
    "Dissolve ambroxan in the alcohol first; add base, jasmine, saffron last. Add 16.0g perfumer's alcohol (20g, 20%), cap, shake 30s. Macerate dark 15-20C 4 weeks, shake weekly; settled when alcohol blast fades and amber turns smooth.",
    "Decant to sprayer, 2-3 sprays pulse points, never rub. Patch-test 24h; respect supplier/IFRA oakmoss limit; flammable, avoid eyes/sun. Store cool/dark, use in 12 months; label with date and batch. Original inspired-by blend, not the commercial formula.",
]


def render_entry():
    return "\n".join(RECIPE_LINES) + "\n"


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(render_entry())
