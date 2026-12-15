#!/usr/bin/env python3
"""Aica Same Face Formula — deterministic make.fun entry (stdlib only)."""
import os

TEXT = """LOCK: Mara Venn, 34 — oval face, scar through left brow, copper bob, green eyes, freckles across nose only.
STYLE: warm gouache editorial, visible brush grain, teal/rust/cream palette, never photorealistic.
LIGHT: soft window light from camera-left at 45 degrees, warm highlights, cool shadows, catchlight at 10 o'clock.
TEMPLATE: "Mara Venn, 34, oval face, left-brow scar, copper bob, green eyes, nose freckles, [ACTION] in [PLACE], wearing [OUTFIT]; warm gouache editorial, brush grain, teal/rust/cream; soft window light camera-left, warm highlights, cool shadows; same face, haircut and age."
SCENES: 1) Mara shelving books, cream sweater, library. 2) Mara fixing a bicycle, rust jacket, rainy street. 3) Mara tasting soup, teal apron, night market.
CHECK: scar still on left brow? Bob unchanged? Freckles nose-only? Light still camera-left? Palette still teal/rust/cream? Any "no" = regenerate; never patch drift with more adjectives."""
LIMIT = 1000


def main():
    if not 1 <= len(TEXT) <= LIMIT or len(TEXT) != 939:
        raise ValueError(f"entry length {len(TEXT)} outside 1..{LIMIT} or not pinned at 939")
    if "\t" in TEXT or "  " in TEXT:
        raise ValueError("entry must contain no tabs or double spaces")
    for slot in ("[ACTION]", "[PLACE]", "[OUTFIT]"):
        if slot not in TEXT:
            raise ValueError(f"template slot {slot} missing")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
