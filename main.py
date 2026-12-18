#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Libre recipe, written deterministically."""

import os

TEXT = """Libre-Inspired Kitchen Perfume (one 30 g bottle, original blend)
Top: lavender oil 0.80 g, mandarin oil 0.70 g, blackcurrant bud absolute 0.25 g, petitgrain oil 0.35 g.
Heart: lavender oil 0.70 g, orange blossom absolute 0.90 g, jasmine absolute 0.60 g.
Base: musk accord 0.70 g, vanilla absolute 0.50 g, cedarwood oil 0.40 g, ambergris accord (ambroxan) 0.15 g.
Plus perfumer's alcohol 23.95 g.
Method: weigh base, heart, then top into a glass bottle; swirl 1 minute. Add alcohol, cap, shake gently. Macerate 2 weeks in a dark cupboard, shaking daily the first week; rest 48 hours, then test on a strip.
Safety: patch-test one spray on your inner elbow, wait 24 hours, and stop if it itches or reddens; keep away from eyes, broken skin and flames."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
