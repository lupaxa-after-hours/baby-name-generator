"""Name selection."""

from __future__ import annotations

import random

import pytest

from lupaxa.baby_name_generator import GENDERS, STYLES, all_names, generate_names
from lupaxa.baby_name_generator.exceptions import EmptyNamePoolError, InvalidOptionError, UnknownStyleError


def test_default_count_is_ten() -> None:
    """A draw without a count returns ten names."""
    names = generate_names(gender="female", rng=random.Random(1))
    assert len(names) == 10
    assert len(set(names)) == 10


def test_each_gender_and_style_can_fill_a_default_draw() -> None:
    """Every gender and style has enough names for the default of ten."""
    for gender in GENDERS:
        for style in STYLES:
            names = generate_names(gender=gender, style=style, rng=random.Random(1))
            assert len(names) == 10
            assert set(names) <= {name.text for name in all_names() if name.gender == gender and style in name.styles}


def test_starts_with_keeps_that_letter() -> None:
    """An include letter keeps only names that start with it."""
    names = generate_names(4, gender="male", style="biblical", starts_with="J", rng=random.Random(2))
    assert len(names) == 4
    assert all(name.casefold().startswith("j") for name in names)


def test_exclude_starts_with_drops_that_letter() -> None:
    """An exclude letter removes names that start with it."""
    names = generate_names(gender="female", exclude_starts_with="a", rng=random.Random(3))
    assert names
    assert all(not name.casefold().startswith("a") for name in names)


def test_seed_repeats_the_same_draw() -> None:
    """The same seed and options return the same names."""
    first = generate_names(gender="male", style="nature", rng=random.Random(7))
    second = generate_names(gender="male", style="nature", rng=random.Random(7))
    assert first == second


def test_count_above_the_pool_is_an_error() -> None:
    """Asking for more names than the filter allows fails."""
    with pytest.raises(EmptyNamePoolError):
        generate_names(1, gender="male", style="biblical", starts_with="q")


def test_unknown_gender_style_letter_and_count() -> None:
    """Bad options name the problem."""
    with pytest.raises(InvalidOptionError, match="unknown gender"):
        generate_names(gender="other")
    with pytest.raises(UnknownStyleError, match="unknown style"):
        generate_names(gender="female", style="royal")
    with pytest.raises(InvalidOptionError, match="starts_with"):
        generate_names(gender="female", starts_with="Ja")
    with pytest.raises(InvalidOptionError, match="count"):
        generate_names(0, gender="female")
    with pytest.raises(InvalidOptionError, match="count"):
        generate_names(True, gender="female")  # type: ignore[arg-type]
