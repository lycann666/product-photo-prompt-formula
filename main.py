#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt.

Deterministic, no network, no secrets. Output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt when that env var is set, otherwise to
output/entry.txt next to this file. No trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "FORMULA (swap only brackets): Studio e-commerce photo of "
    "[product, material/color] on [surface], centered, 70% of square frame. "
    "Lighting: [large softbox upper-left, gentle fill, soft shadow lower-right]. "
    "Background: [seamless matte pastel, faint horizon glow]. "
    "Angle: [45° three-quarter, slightly above]. "
    "Lens: [85mm, f/8, sharp front-to-back]. "
    "Style: [premium minimal, true color, no text/watermark/hands/extra objects]. "
    "EXAMPLE: Amber glass serum dropper bottle on pale stone disc, centered, "
    "70% of square frame; large softbox upper-left, gentle fill, soft shadow "
    "lower-right; seamless matte blush, faint horizon glow; 45° three-quarter, "
    "slightly above; 85mm, f/8, sharp front-to-back; premium minimal, true "
    "color, no text/watermark/hands/extra objects."
)

REQUIRED_SLOTS = ("Lighting", "Background", "Angle", "Lens", "Style")
MIN_CHARACTERS = 1
MAX_CHARACTERS = 780
MAX_WORDS_EXCLUSIVE = 120  # the formula must stay under 120 words
MIN_PLACEHOLDERS = 5  # at least one bracketed placeholder per slot


def _check_encoding_and_shape(entry: str) -> None:
    """Gate: non-blank, no edge whitespace, clean UTF-8 round-trip."""
    if not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if entry != entry.strip():
        raise ValueError(
            "entry has leading/trailing whitespace; entry.txt must start "
            "and end with visible text and carry no trailing newline"
        )
    try:
        encoded = entry.encode("utf-8")
        encoded.decode("utf-8")
    except UnicodeError as exc:
        raise ValueError(f"entry is not valid UTF-8 text: {exc}") from exc


def _check_size_limits(entry: str) -> None:
    """Gate: 1-780 characters and under 120 words, naming the breach."""
    characters = len(entry)
    if characters < MIN_CHARACTERS:
        raise ValueError(
            f"entry is {characters} characters, below the "
            f"{MIN_CHARACTERS}-character minimum"
        )
    if characters > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {characters} characters, "
            f"{characters - MAX_CHARACTERS} over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    words = len(entry.split())
    if words >= MAX_WORDS_EXCLUSIVE:
        raise ValueError(
            f"entry is {words} words, limit is under "
            f"{MAX_WORDS_EXCLUSIVE} words"
        )


def _split_formula_and_example(entry: str) -> tuple[str, str]:
    """Gate: exactly one FORMULA template, then exactly one EXAMPLE."""
    if entry.count("FORMULA") != 1:
        raise ValueError(
            f"entry must carry exactly one FORMULA label, "
            f"found {entry.count('FORMULA')}"
        )
    if entry.count("EXAMPLE:") != 1:
        raise ValueError(
            f"entry must carry exactly one EXAMPLE: label, "
            f"found {entry.count('EXAMPLE:')}"
        )
    formula, example = entry.split("EXAMPLE:", 1)
    if "FORMULA" not in formula:
        raise ValueError("FORMULA template must come before the EXAMPLE")
    if not example.strip():
        raise ValueError("EXAMPLE: label is present but the example is empty")
    return formula, example


def _check_placeholders(formula: str) -> None:
    """Gate: balanced, non-empty [...] placeholders in the template."""
    opens = formula.count("[")
    closes = formula.count("]")
    if opens != closes:
        raise ValueError(
            f"unbalanced placeholders in FORMULA: {opens} '[' "
            f"against {closes} ']'"
        )
    if opens < MIN_PLACEHOLDERS:
        raise ValueError(
            f"FORMULA carries {opens} bracketed placeholders, "
            f"needs at least {MIN_PLACEHOLDERS} (one per slot)"
        )
    rest = formula
    while "[" in rest:
        _, _, rest = rest.partition("[")
        content, separator, rest = rest.partition("]")
        if not separator:
            raise ValueError("placeholder '[' has no closing ']'")
        if not content.strip():
            raise ValueError("placeholder [...] must not be empty")
        if "[" in content:
            raise ValueError(f"nested placeholder is not allowed: [{content}]")


def _check_slots(formula: str) -> None:
    """Gate: every photographic slot present, in order, with a value.

    Each slot must appear as ``Name: [value]`` so the person filling the
    formula swaps a bracketed value instead of guessing what belongs in
    that slot. Slots must also keep the Lighting -> Style order, which is
    the order a seller reads a studio setup in.
    """
    position = -1
    for slot in REQUIRED_SLOTS:
        label = f"{slot}:"
        occurrences = formula.count(label)
        if occurrences == 0:
            raise ValueError(
                f"missing photographic slot: {label} "
                f"(required slots: {', '.join(REQUIRED_SLOTS)})"
            )
        if occurrences > 1:
            raise ValueError(
                f"slot {label} appears {occurrences} times, expected once"
            )
        index = formula.index(label)
        if index < position:
            raise ValueError(
                f"slot {label} is out of order; slots must run "
                f"{' -> '.join(REQUIRED_SLOTS)}"
            )
        position = index
        value = formula[index + len(label):].lstrip()
        if not value.startswith("["):
            raise ValueError(
                f"slot {label} must carry a bracketed placeholder value, "
                f"e.g. '{label} [...]'"
            )
        content, separator, _ = value[1:].partition("]")
        if not separator or not content.strip():
            raise ValueError(f"slot {label} placeholder [...] must be filled")


def _check_example(example: str) -> None:
    """Gate: the example is one fully filled scene, no placeholders."""
    if "[" in example or "]" in example:
        raise ValueError(
            "EXAMPLE must be fully filled with a concrete product scene, "
            "no [...] placeholders left"
        )
    if len(example.split()) < 10:
        raise ValueError(
            "EXAMPLE is too short to show the slots filled as a real scene"
        )


def validate(entry: str) -> None:
    """Fail hard if the entry breaks any gate, naming the failed check."""
    _check_encoding_and_shape(entry)
    _check_size_limits(entry)
    formula, example = _split_formula_and_example(entry)
    _check_placeholders(formula)
    _check_slots(formula)
    _check_example(example)


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ENTRY.encode("utf-8"))
    print(
        f"wrote {target} ({len(ENTRY)} characters, "
        f"{len(ENTRY.split())} words)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
