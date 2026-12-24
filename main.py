#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes a DIY fragrance formula inspired by Santal 33 — top, heart and
base notes in grams, a dilution ratio, mixing and maceration steps and
a patch-test safety note — to /output/entry.txt. The validator re-adds
every gram amount with Decimal arithmetic, so the recipe cannot drift
from its stated totals. Python 3 standard library only; no network.
"""

import os
import re
from decimal import Decimal

ENTRY = (
    "Santal 33-inspired eau de parfum (not the original) — 30.00g at "
    "15% concentrate.\n"
    "Top: cardamom oil 0.30g; violet leaf absolute 0.05g.\n"
    "Heart: orris (iris) butter 0.30g; papyrus (cypriol) oil 0.20g; "
    "leather accord 0.25g.\n"
    "Base: sandalwood oil 1.60g; Polysantol 0.90g; Iso E Super 0.60g; "
    "ambroxan 0.15g; Virginia cedarwood oil 0.15g.\n"
    "Concentrate 4.50g + perfumer's ethanol 25.50g = 30.00g.\n"
    "Method: dissolve the ambroxan in the ethanol (gentle warmth, no "
    "flame); weigh base, then heart, then top notes into a glass "
    "bottle, add the ethanol, swirl. Seal, keep dark and cool 4 weeks "
    "to macerate, shaking daily the first week. Chill 24h, "
    "coffee-filter if hazy, then bottle.\n"
    "Safety: patch-test on the inner elbow and wait 24h before "
    "wearing; keep off eyes, broken or irritated skin; violet leaf "
    "and leather accord are potent — do not exceed the amounts; "
    "check your suppliers' IFRA limits; flammable, keep from children."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 1000
CONCENTRATE_G = Decimal("4.50")
ETHANOL_G = Decimal("25.50")
TOTAL_G = Decimal("30.00")
GRAMS = re.compile(r"(\d+\.\d\d)g")


def _line_grams(text: str, label: str) -> Decimal:
    for line in text.splitlines():
        if line.startswith(label):
            return sum(
                (Decimal(amount) for amount in GRAMS.findall(line)),
                Decimal("0"),
            )
    raise ValueError(f"formula is missing its {label!r} line")


def validate_entry(text: str) -> str:
    """Return text unchanged, or raise ValueError if it breaks the gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    lowered = text.lower()
    for required in (
        "santal 33-inspired",
        "not the original",
        "top:",
        "heart:",
        "base:",
        "15% concentrate",
        "macerate",
        "patch-test",
        "ifra",
    ):
        if required not in lowered:
            raise ValueError(f"formula must mention {required!r}")
    # The weighed notes must add up to the stated concentrate, and the
    # dilution must be exactly 15% of the stated total.
    notes_g = (
        _line_grams(text, "Top:")
        + _line_grams(text, "Heart:")
        + _line_grams(text, "Base:")
    )
    if notes_g != CONCENTRATE_G:
        raise ValueError(
            f"notes add up to {notes_g}g, not the stated {CONCENTRATE_G}g"
        )
    if CONCENTRATE_G + ETHANOL_G != TOTAL_G:
        raise ValueError("concentrate plus ethanol must equal the total")
    if CONCENTRATE_G / TOTAL_G != Decimal("0.15"):
        raise ValueError("concentrate must be 15% of the total")
    for stated in ("4.50g", "25.50g", "30.00g"):
        if stated not in text:
            raise ValueError(f"formula must state {stated}")
    return text


def write_entry(path: str = OUTPUT_PATH, text: str = ENTRY) -> str:
    """Validate, write, and read back the entry; return what was read."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    validate_entry(written)
    if written != text:
        raise ValueError("readback does not match the entry that was written")
    return written


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
