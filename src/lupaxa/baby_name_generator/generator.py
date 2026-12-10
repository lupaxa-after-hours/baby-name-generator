"""Select baby names. Randomness is always an explicit Random instance."""

from __future__ import annotations

import random

from lupaxa.baby_name_generator.catalogue import BabyName, Gender, Style, all_names
from lupaxa.baby_name_generator.exceptions import EmptyNamePoolError, InvalidOptionError, UnknownStyleError


def generate_names(
    count: int = 10,
    *,
    gender: str,
    style: str | None = None,
    starts_with: str | None = None,
    exclude_starts_with: str | None = None,
    rng: random.Random | None = None,
) -> tuple[str, ...]:
    """Return ``count`` names for ``gender``, without duplicates.

    ``style`` limits the draw to one style. ``starts_with`` keeps names that
    begin with that letter. ``exclude_starts_with`` drops names that begin
    with that letter. The default count is 10. ``rng`` makes a draw repeatable.
    """
    chosen_gender = _gender(gender)
    chosen_style = _style(style)
    include = _letter(starts_with, "starts_with")
    exclude = _letter(exclude_starts_with, "exclude_starts_with")
    chosen_count = _count(count)
    pool = _pool(chosen_gender, chosen_style, include, exclude)
    if chosen_count > len(pool):
        raise EmptyNamePoolError(f"{len(pool)} names match these options; asked for {chosen_count}")
    picker = random.Random() if rng is None else rng
    picked = picker.sample(pool, chosen_count)
    return tuple(name.text for name in picked)


def _pool(gender: Gender, style: Style | None, include: str | None, exclude: str | None) -> tuple[BabyName, ...]:
    matches: list[BabyName] = []
    for name in all_names():
        if name.gender != gender:
            continue
        if style is not None and style not in name.styles:
            continue
        initial = name.text[0].casefold()
        if include is not None and initial != include:
            continue
        if exclude is not None and initial == exclude:
            continue
        matches.append(name)
    return tuple(matches)


def _gender(value: str) -> Gender:
    if isinstance(value, str) and value.casefold() == "female":
        return "female"
    if isinstance(value, str) and value.casefold() == "male":
        return "male"
    raise InvalidOptionError(f"unknown gender: {value}")


def _style(value: str | None) -> Style | None:
    if value is None:
        return None
    if isinstance(value, str) and value.casefold() == "biblical":
        return "biblical"
    if isinstance(value, str) and value.casefold() == "modern":
        return "modern"
    if isinstance(value, str) and value.casefold() == "nature":
        return "nature"
    if isinstance(value, str) and value.casefold() == "traditional":
        return "traditional"
    raise UnknownStyleError(f"unknown style: {value}")


def _letter(value: str | None, label: str) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str) or len(value) != 1 or not value.isalpha():
        raise InvalidOptionError(f"{label} must be a single letter")
    return value.casefold()


def _count(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise InvalidOptionError("count must be a positive integer")
    return value
