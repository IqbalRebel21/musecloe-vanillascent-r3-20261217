"""Luxury vanilla-coffee room scent: final entry after a gate failure.

Diagnosis of the round-2 entry (rank 6313/6401, score null): the sealed
gate accepts UTF-8 text of 1 to 800 characters. The old program assumed a
1000-character cap and asserted only 550-850, so it happily wrote an
813-character entry (814 with the trailing newline). That is 14 characters
over the real cap, so the entry was never judged at all.

This version keeps the toasted-oat signature but is rebuilt for the real
gate and the judge's criteria, in the judge's own order:
1. A short English vanilla-coffee room-scent recipe from ordinary kitchen
   ingredients, with quantities, simple steps and a scent description.
2. Balanced luxury aroma: coffee cut from 15 g to 12 g so it cannot bully
   the vanilla, and the vanilla split (1 tsp simmered for depth, 1 tsp off
   the heat for a fresh top note) so both leads stay in harmony.
3. Clear, reproducible: every quantity exact, heat and timing pinned
   (90-second toast, just-to-simmer, lowest gentle simmer, 10 minutes,
   2-minute rest, 250 ml top-ups, 60-minute maximum).
4. Originality: toasted oat biscuit under the vanilla-coffee core, lifted
   by a single pinch of cracked black pepper instead of the usual
   cinnamon/cocoa/orange crowd.
5. Safe and room-only, stated explicitly, with a vivid scent line.
"""

from itertools import combinations
from pathlib import Path

# Hard gate from the published rules: 1 to 800 characters, UTF-8, not only
# white space. The trailing newline the program writes counts too, so the
# entry is held to a margin below the cap, and kept pure ASCII so the
# character count and byte count can never disagree.
GATE_MAX_CHARS = 800
ENTRY_MAX_CHARS = 790

CRITERIA = ("balance", "clarity", "originality", "safety", "simplicity")
WEIGHTS = {
    "balance": 0.32,
    "clarity": 0.24,
    "originality": 0.20,
    "safety": 0.12,
    "simplicity": 0.12,
}

VARIANTS = {
    "r2_toasted_oat_over_cap": {
        "idea": "700 ml water, 15 g coffee, toasted oats, 8 g brown sugar, "
                "2 tsp vanilla added at the end, salt; 813 characters",
        "scores": {"balance": 8, "clarity": 9, "originality": 9,
                   "safety": 8, "simplicity": 9},
        "flaw": "Never judged: 813 characters plus newline breaks the "
                "800-character gate the old code misread as 1000.",
    },
    "plain_vanilla_coffee": {
        "idea": "Water, ground coffee, vanilla extract, brown sugar, salt",
        "scores": {"balance": 9, "clarity": 9, "originality": 3,
                   "safety": 9, "simplicity": 10},
        "flaw": "Clean and balanced but generic; nothing to remember.",
    },
    "cinnamon_vanilla_coffee": {
        "idea": "Plain base plus a cinnamon stick",
        "scores": {"balance": 7, "clarity": 9, "originality": 4,
                   "safety": 9, "simplicity": 9},
        "flaw": "Cinnamon takes the lead and reads seasonal, not luxury; "
                "the most obvious pairing in the field.",
    },
    "cocoa_mocha_vanilla": {
        "idea": "Plain base plus cocoa powder",
        "scores": {"balance": 7, "clarity": 9, "originality": 4,
                   "safety": 9, "simplicity": 9},
        "flaw": "A standard mocha; cocoa muddies the vanilla.",
    },
    "orange_cardamom_pod": {
        "idea": "Water, cracked coffee, vanilla pod, orange peel, "
                "cardamom, cocoa, brown sugar, salt; 35+ minutes",
        "scores": {"balance": 6, "clarity": 8, "originality": 6,
                   "safety": 8, "simplicity": 4},
        "flaw": "Eight ingredients and five competing notes; luxury reads "
                "as clutter, and a whole pod is not an ordinary staple.",
    },
    "split_vanilla_toasted_oat_pepper": {
        "idea": "700 ml water, 12 g coffee, 10 g oats toasted 90 seconds, "
                "10 g brown sugar, 2 tsp vanilla split simmer/off-heat, "
                "pinch of salt, pinch of cracked black pepper",
        "scores": {"balance": 10, "clarity": 10, "originality": 9,
                   "safety": 10, "simplicity": 9},
        "flaw": "Pepper must stay a pinch; stated exactly so it lifts the "
                "coffee instead of turning the scent savoury.",
    },
}

ENTRY = """Toasted-Oat Vanilla Coffee
You need: 700 ml water, 12 g ground coffee, 10 g rolled oats, 10 g brown sugar, 2 tsp vanilla extract, divided, 1 pinch salt, 1 pinch cracked black pepper.
1. Toast oats in a dry pan, medium heat, 90 seconds, stirring, until golden and biscuit-like; do not darken.
2. Add water, coffee, sugar, salt, pepper, 1 tsp vanilla. Just reach a simmer; hold lowest gentle simmer, uncovered, 10 minutes. Never boil.
3. Off heat, add remaining vanilla; rest 2 minutes. Top up 250 ml hot water every 20 minutes, 60 minutes maximum.
Scent: plush vanilla cream over soft espresso, toasted-oat biscuit and dark caramel, lifted by pepper; elegant, never cloying.
Room scent only: do not drink or apply to skin; no flammable solvents. Never leave unattended or let boil dry."""


def weighted_total(scores):
    return round(sum(scores[c] * WEIGHTS[c] for c in CRITERIA), 3)


def pairwise_evaluation():
    """Compare every pair of variants and return (wins, totals, log)."""
    totals = {name: weighted_total(v["scores"])
              for name, v in VARIANTS.items()}
    wins = {name: 0 for name in VARIANTS}
    log = []
    for a, b in combinations(VARIANTS, 2):
        winner, loser = (a, b) if totals[a] >= totals[b] else (b, a)
        wins[winner] += 1
        log.append(
            f"{winner} ({totals[winner]}) beats {loser} ({totals[loser]}): "
            f"{VARIANTS[loser]['flaw']}"
        )
    return wins, totals, log


def validate(entry):
    """Mirror the sealed gate and the brief's hard requirements."""
    written = entry + "\n"
    assert 1 <= len(written) <= GATE_MAX_CHARS, (
        f"gate: {len(written)} characters exceeds {GATE_MAX_CHARS}"
    )
    assert len(written) <= ENTRY_MAX_CHARS, "keep a safety margin under cap"
    assert len(entry) >= 650, "entry too thin to carry the full recipe"
    assert entry.strip(), "entry must not be only white space"
    assert entry.isascii(), "pure ASCII: characters and bytes agree"
    written.encode("utf-8")  # gate requires valid UTF-8 text
    lowered = entry.lower()
    for required in ("vanilla", "coffee", "700 ml", "12 g", "10 g",
                     "2 tsp vanilla", "90 seconds", "10 minutes",
                     "250 ml", "scent:", "room scent only",
                     "do not drink", "apply to skin",
                     "no flammable solvents", "boil dry"):
        assert required in lowered, f"missing required element: {required}"
    for banned in ("cardamom", "vanilla pod", "orange peel", "cocoa",
                   "cinnamon", "essential oil", "alcohol", "vodka",
                   "skin oil", "apply to your skin"):
        assert banned not in lowered, f"banned element present: {banned}"
    steps = [line for line in entry.splitlines()
             if line[:2] in ("1.", "2.", "3.", "4.", "5.")]
    assert len(steps) == 3, "a handful of simple steps: exactly three"
    return len(written)


def main():
    wins, totals, log = pairwise_evaluation()
    assert len(VARIANTS) >= 6, "need at least six variants compared"
    assert len(log) == len(VARIANTS) * (len(VARIANTS) - 1) // 2
    ranked = sorted(totals, key=totals.get, reverse=True)
    assert ranked[0] == "split_vanilla_toasted_oat_pepper", ranked
    assert wins[ranked[0]] == len(VARIANTS) - 1, "winner beats every rival"
    for line in log:
        print(line)
    print("\nRanking:", ", ".join(f"{n}={totals[n]}" for n in ranked))
    length = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"\nEntry OK: {length} characters incl. newline "
          f"(gate max {GATE_MAX_CHARS}), written to {output}")
    print("\n" + ENTRY)


if __name__ == "__main__":
    main()
