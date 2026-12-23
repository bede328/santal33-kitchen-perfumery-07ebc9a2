#!/usr/bin/env python3
"""Write a DIY Santal 33-inspired fragrance formula to /output/entry.txt.

Batch: 50.00g at 20% extrait (1:4 concentrate:ethanol).
Concentrate tiers sum to 10.00g: top 0.45 + heart 1.40 + base 8.15.
"""
import os

LINES = [
    "Santal 33-inspired extrait, 50.00g at 20% (1:4 concentrate:ethanol): "
    "10.00g concentrate + 40.00g perfumer's alcohol (96% ethanol).",
    "Top (0.45g): cardamom oil 0.35g; violet leaf absolute 0.10g.",
    "Heart (1.40g): orris (iris) butter 0.60g; papyrus (cypriol) oil 0.45g; "
    "leather accord 0.35g.",
    "Base (8.15g): sandalwood oil/accord 3.80g; Atlas cedarwood 1.90g; "
    "ambroxan 1.20g; Iso E Super 0.85g; ethylene brassylate (musk) 0.40g.",
    "Sum: 0.45+1.40+8.15=10.00g; 10.00+40.00=50.00g. "
    "Sandalwood-led, creamy, lightly smoky-leathery.",
    "Mix: dissolve ambroxan + ethylene brassylate in part of the ethanol, "
    "~30C water bath, no flame. Stir in base, heart, then top; "
    "add remaining ethanol; seal in amber glass.",
    "Macerate 4 weeks cool/dark, shaking daily week 1 then weekly. "
    "Chill, coffee-filter, rest 1 week, bottle.",
    "Patch test: 1 drop/spray inner elbow/forearm, wait 24h; stop if "
    "redness, itch or burning. Avoid eyes, broken skin, flame; "
    "use IFRA-compliant materials.",
]

ENTRY = "\n".join(LINES)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
