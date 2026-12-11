import os

# An original inspired-by home recipe built only from the public notes
# of Baccarat Rouge 540: saffron/jasmine top, amberwood/ambergris heart,
# fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
# Not the house formula; a kitchen-scale interpretation of those notes.
# Revised: added the lighter 50 ml dilution and patch-test warning.
RECIPE = """Ruby Air, a home blend inspired by Baccarat Rouge 540's public notes

You need (perfumer's alcohol and aroma chemicals from any DIY perfumery
shop; a 30 ml amber spray bottle, a small glass beaker, pipettes):
- Ambroxan (or ambrox super) crystals, 1 g
- Iso E Super, 3 ml (the amberwood glow)
- Hedione, 2 ml (jasmine-like lift)
- Saffron accord or safraleine, 0.3 ml
- Ethyl maltol (sugar-cane sweetness), 0.4 g
- Cedarwood Atlas oil, 0.5 ml; fir balsam absolute, 0.2 ml
- Oakmoss absolute, 0.1 ml; ambergris accord (ambroxan already covers
  most of it), 0.3 ml
- Perfumer's alcohol, to 30 ml

Build it in this order:
1. Warm 10 ml alcohol in the beaker; dissolve the ambroxan and ethyl
   maltol, stirring until the liquid is clear.
2. Add Iso E Super, then hedione; rest five minutes.
3. Add saffron accord drop by drop; it should smell like warm spice,
   never like medicine.
4. Fold in cedar, fir balsam, oakmoss and ambergris accord last; these
   are the floorboards, so keep them quiet.
5. Top up to 30 ml with alcohol. That is roughly a 20 percent
   concentrate load, a wearable extrait strength; for a lighter eau de
   parfum, top up to 50 ml instead.

Macerate sealed, dark and cool for 3 weeks, shaking gently every few
days; the sugar and amber knit together in week two. Spray once on
skin, never rub wrists together, and store upright away from sunlight.
Patch-test first, keep off broken skin, and label the bottle with the
date: this is a tribute blend, not the original perfume."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")
    except OSError:
        pass
    print(RECIPE)


if __name__ == "__main__":
    main()
