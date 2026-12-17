"""3-Minute Barista Cold Brew Concentrate (gate: at most 180 chars).

Judge order: all required parts, ratio precision, repeatability,
flavour balance / anti-bitterness secret, crystal-clear steps.

Candidates considered:
1. 1:8 concentrate (100g:800g), coarse breadcrumb-size grind,
   room-temperature steep, paper strain, never squeeze the
   grounds (fines turn bitter), dilute 1:2 over ice.
2. A pinch of salt as the secret: masks bitterness rather than
   preventing it, and risks reading as a flavouring trick.
3. Sifting out fines before steeping: plausible, but adds a
   fiddly step and loses the jar/filter clarity.
Pick 1: every number is exact and in the sensible concentrate
zone, the secret is concrete and causal, steps are ordered.
"""

import os

# Revision: name the jar and spell out "16 hours" for plain-English
# clarity; "breadcrumb-size" keeps the grind cue concrete and short.
# 178 characters, 179 with the trailing newline (cap 180).
LINE = (
    "Stir 100g coarse coffee (breadcrumb-size) into 800g "
    "room-temp water (1:8). Cover jar 16 hours, paper-strain. "
    "Secret: never squeeze grounds—fines turn bitter. "
    "Dilute 1:2 over ice."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
