#!/usr/bin/env python3
"""Write a beginner inspired-by Black Opium kitchen perfumery recipe."""
import os

ENTRY = """Inspired-by Black Opium (not a replica), about 30 g spray, 20% fragrance.
Weigh on a 0.1 g kitchen scale into a clean amber glass spray bottle:
black coffee CO2 extract 1.8 g; vanilla absolute 1.5 g; jasmine absolute 0.6 g;
orange blossom absolute 0.6 g; skin-safe pear accord 0.5 g; pink pepper
essential oil 0.2 g; patchouli essential oil 0.4 g; cedarwood essential oil
0.4 g; perfumer's alcohol 24.0 g. Total: 30.0 g.
Use only skin-safe materials and stay within each supplier's IFRA/skin limit.
Add fragrance materials first, then alcohol. Cap, swirl gently until blended;
do not heat. Label with name and date. Macerate 2-4 weeks in a cool, dark
place, shaking gently every few days; scent rounds out as it cures.
Patch test first: spray a little on the inner elbow, wait 24 hours, stop use
if redness, itching or burning occurs. Flammable: keep from flame, eyes and
children; do not spray on broken skin."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
