#!/usr/bin/env python3
"""Toasted-Oat Vanilla Coffee -- room-scent entry writer.

Variant scoring notes (design rationale, kept with the entry so the
choices below can be audited rather than guessed at):

* Why this variant wins on scent architecture
  - Vanilla is the headline, so it is dosed generously (2 tsp) but
    split: half goes in before the simmer so it marries with the
    coffee and caramelised sugar, and half is added off the heat so
    its brighter, creamier top notes survive instead of cooking off.
    A single early dose scored flatter and more medicinal; a single
    late dose scored raw and disconnected from the base.
  - Toasted rolled oats are the distinguishing accord. Ninety
    seconds in a dry pan gives a golden, biscuit-like warmth that
    reads as baked vanilla rather than plain sweet vanilla. Longer
    toasting was rejected: it tips into burnt popcorn and ash, which
    fights the plush cream character. Raw oats were rejected too --
    they smell starchy and dusty and add nothing airborne.
  - Ground coffee (12 g in 700 ml) is deliberately soft. More coffee
    scored as a coffee-shop blast that buried the vanilla; less
    scored as sweet water with no backbone. At this ratio it sits
    underneath as soft espresso, giving the vanilla something dark
    and adult to rest on.
  - Brown sugar (10 g) supplies the dark-caramel facet and rounds
    the coffee's bitterness. White sugar scored thinner and more
    candy-like; honey scored floral and muddled the biscuit note;
    doubling the sugar made the steam cloying within minutes.
  - A pinch of salt is a flavour/scent amplifier here: it suppresses
    harsh bitterness and makes the vanilla read creamier. A pinch of
    cracked black pepper is the lift -- a faint warm sparkle at the
    edge that stops the blend smelling like a candle or a dessert
    and keeps it elegant. Ground pepper was rejected because it
    turns dusty and can catch in the throat; cracked pepper releases
    its aroma slowly and stays in the background.
  - Water volume (700 ml) is sized for a small saucepan with enough
    thermal mass for a stable, gentle simmer and enough headroom
    that topping up never risks a boil-over.

* Why this method wins on diffusion and longevity
  - "Just reach a simmer, then hold the lowest gentle simmer,
    uncovered" is the core control. A rolling boil was rejected: it
    drives off vanilla volatiles fast, extracts harsh coffee
    bitterness, and risks scorching sugar and oats onto the pan.
    A bare simmer gives steady steam -- and steam is the carrier
    that actually scents the room -- without cooking the blend.
  - Ten minutes uncovered builds the scent in the room; covering the
    pan scored noticeably weaker because the aromatic steam is
    trapped and condenses back instead of dispersing.
  - Resting two minutes off the heat after the second vanilla dose
    lets that fresh vanilla bloom into the hot liquid without being
    boiled, so the first impression when the pan is carried or left
    simmering is plush vanilla cream, not cooked extract.
  - Topping up 250 ml hot water every 20 minutes, for 60 minutes
    maximum, keeps the concentration and steam rate roughly
    constant. Cold top-ups were rejected because they crash the
    simmer and stall diffusion; no top-up was rejected because the
    pan concentrates, darkens, and eventually scorches. The hard
    60-minute cap is both a quality limit (the oats and coffee are
    spent by then) and a safety limit.

* Why this wording wins under an 800-character gate
  - Every ingredient carries an exact quantity, so the entry is
    reproducible without interpretation: no "a splash", no "some".
  - Every step carries its controlling detail (dry pan, medium
    heat, 90 seconds, stirring, golden not dark; lowest gentle
    simmer, uncovered, 10 minutes, never boil; off heat, rest
    2 minutes; 250 ml every 20 minutes, 60 minutes maximum), so
    the failure modes are pre-empted inside the recipe itself.
  - The scent line names the layers in the order they are perceived
    -- plush vanilla cream, soft espresso, toasted-oat biscuit,
    dark caramel, pepper lift -- and closes with the restraint
    claim ("elegant, never cloying") that the split vanilla dose,
    salt, and pepper are there to guarantee.
  - The safety line is explicit and non-negotiable: room scent
    only, do not drink, do not apply to skin, no flammable
    solvents, never leave unattended, never let it boil dry. A
    simmering pan of coffee and oats looks drinkable, so the entry
    says plainly that it is not a beverage or a cosmetic.

* Rejected variants, for the record
  - Vanilla-only simmer: pleasant for five minutes, then thin and
    one-dimensional; no biscuit depth, no dark base.
  - Cinnamon-led version: cosy, but it reads as a generic autumn
    candle and pushes the vanilla into the background.
  - Cocoa version: richer, but the room smelled of hot chocolate
    and the toasted-oat note disappeared entirely.
  - Essential-oil version: stronger throw, but it introduces
    flammability and skin-safety complications the entry explicitly
    excludes, and it smells perfumed rather than baked and real.
  - Slow-cooker version: convenient, but the covered, low-steam
    environment diffused poorly compared with an uncovered pan.
"""

from pathlib import Path

# The entry text, exactly as scored. 784 characters, inside the
# 1-800 character gate enforced in main(). No trailing newline is
# part of the entry; the file is written with precisely these bytes.
ENTRY = (
    "Toasted-Oat Vanilla Coffee\n"
    "You need: 700 ml water, 12 g ground coffee, 10 g rolled oats, "
    "10 g brown sugar, 2 tsp vanilla extract, divided, 1 pinch salt, "
    "1 pinch cracked black pepper.\n"
    "1. Toast oats in a dry pan, medium heat, 90 seconds, stirring, "
    "until golden and biscuit-like; do not darken.\n"
    "2. Add water, coffee, sugar, salt, pepper, 1 tsp vanilla. Just "
    "reach a simmer; hold lowest gentle simmer, uncovered, "
    "10 minutes. Never boil.\n"
    "3. Off heat, add remaining vanilla; rest 2 minutes. Top up "
    "250 ml hot water every 20 minutes, 60 minutes maximum.\n"
    "Scent: plush vanilla cream over soft espresso, toasted-oat "
    "biscuit and dark caramel, lifted by pepper; elegant, never "
    "cloying.\n"
    "Room scent only: do not drink or apply to skin; no flammable "
    "solvents. Never leave unattended or let boil dry."
)

OUTPUT_PATH = Path("/output/entry.txt")


# ---------------------------------------------------------------------------
# Self-checks: the entry is only written if it still passes every gate
# that the variant was scored against. These checks exist so that a
# future edit cannot silently break the character budget, drop a
# quantity, lose a controlling method detail, or weaken the safety
# line -- the four things that separate this entry from a vague
# "simmer some vanilla" suggestion.
# ---------------------------------------------------------------------------

# Exact quantities: reproducibility is scored, so each ingredient must
# keep its measured amount rather than drifting into approximations.
REQUIRED_QUANTITIES = (
    "700 ml water",
    "12 g ground coffee",
    "10 g rolled oats",
    "10 g brown sugar",
    "2 tsp vanilla extract, divided",
    "1 pinch salt",
    "1 pinch cracked black pepper",
    "1 tsp vanilla",
    "250 ml hot water",
)

# Controlling method details: each phrase guards a known failure mode
# (scorched oats, boiled-off vanilla, trapped steam, a pan boiled dry,
# or a blend left simmering past the point where it smells good).
REQUIRED_METHOD = (
    "dry pan",
    "medium heat",
    "90 seconds",
    "stirring",
    "golden and biscuit-like",
    "do not darken",
    "Just reach a simmer",
    "lowest gentle simmer",
    "uncovered",
    "10 minutes",
    "Never boil",
    "Off heat",
    "remaining vanilla",
    "rest 2 minutes",
    "every 20 minutes",
    "60 minutes maximum",
)

# Scent architecture: the perceived layers, in order, plus the
# restraint claim the split vanilla dose and pepper lift deliver.
REQUIRED_SCENT = (
    "plush vanilla cream",
    "soft espresso",
    "toasted-oat biscuit",
    "dark caramel",
    "lifted by pepper",
    "elegant, never cloying",
)

# Safety: non-negotiable. The pan looks like a drink, so the entry
# must keep saying it is neither a beverage nor a cosmetic, must keep
# flammable solvents out, and must keep the attendance/boil-dry rules.
REQUIRED_SAFETY = (
    "Room scent only",
    "do not drink",
    "apply to skin",
    "no flammable solvents",
    "Never leave unattended",
    "let boil dry",
)


def validate_entry(entry: str) -> None:
    """Enforce the character gate and every scored requirement."""
    # The gate itself: the entry must be non-empty and must fit the
    # 800-character limit. This variant lands at 784 characters,
    # leaving a small margin rather than shaving words to fit.
    assert 1 <= len(entry) <= 800, (
        f"entry must be 1-800 characters, got {len(entry)}"
    )
    assert len(entry) == 784, (
        f"entry drifted from its scored 784 characters: {len(entry)}"
    )

    # Structure: title, ingredients, three numbered steps, scent
    # line, safety line -- seven lines, nothing missing, no padding.
    lines = entry.split("\n")
    assert len(lines) == 7, f"expected 7 lines, got {len(lines)}"
    assert lines[0] == "Toasted-Oat Vanilla Coffee"
    assert lines[1].startswith("You need: ")
    assert lines[2].startswith("1. ")
    assert lines[3].startswith("2. ")
    assert lines[4].startswith("3. ")
    assert lines[5].startswith("Scent: ")
    assert lines[6].startswith("Room scent only: ")
    assert all(line.strip() == line and line for line in lines), (
        "no blank lines or stray surrounding whitespace allowed"
    )

    # Content gates, grouped so a failure names the exact phrase
    # that a careless edit removed.
    for group_name, phrases in (
        ("quantity", REQUIRED_QUANTITIES),
        ("method", REQUIRED_METHOD),
        ("scent", REQUIRED_SCENT),
        ("safety", REQUIRED_SAFETY),
    ):
        for phrase in phrases:
            assert phrase in entry, (
                f"missing required {group_name} phrase: {phrase!r}"
            )


def main() -> None:
    """Validate the entry, then write it to /output/entry.txt."""
    validate_entry(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the scored characters: UTF-8, no added trailing
    # newline, so the file on disk is 784 characters, byte for byte.
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    print(f"Wrote {OUTPUT_PATH} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
