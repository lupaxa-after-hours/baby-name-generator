"""Built-in baby names, grouped by gender and style."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from lupaxa.baby_name_generator.exceptions import BabyNameError

Gender = Literal["female", "male"]
Style = Literal["biblical", "modern", "nature", "traditional"]

GENDERS: tuple[Gender, ...] = ("female", "male")
STYLES: tuple[Style, ...] = ("biblical", "modern", "nature", "traditional")

_ENTRIES: tuple[tuple[str, Gender, Style], ...] = (
    ("Abigail", "female", "biblical"),
    ("Anna", "female", "biblical"),
    ("Deborah", "female", "biblical"),
    ("Dinah", "female", "biblical"),
    ("Elizabeth", "female", "biblical"),
    ("Elizabeth", "female", "traditional"),
    ("Esther", "female", "biblical"),
    ("Eve", "female", "biblical"),
    ("Hannah", "female", "biblical"),
    ("Joanna", "female", "biblical"),
    ("Judith", "female", "biblical"),
    ("Leah", "female", "biblical"),
    ("Lydia", "female", "biblical"),
    ("Martha", "female", "biblical"),
    ("Mary", "female", "biblical"),
    ("Mary", "female", "traditional"),
    ("Miriam", "female", "biblical"),
    ("Naomi", "female", "biblical"),
    ("Rachel", "female", "biblical"),
    ("Rebecca", "female", "biblical"),
    ("Ruth", "female", "biblical"),
    ("Sarah", "female", "biblical"),
    ("Agnes", "female", "traditional"),
    ("Alice", "female", "traditional"),
    ("Anne", "female", "traditional"),
    ("Beatrice", "female", "traditional"),
    ("Catherine", "female", "traditional"),
    ("Charlotte", "female", "traditional"),
    ("Clara", "female", "traditional"),
    ("Dorothy", "female", "traditional"),
    ("Edith", "female", "traditional"),
    ("Eleanor", "female", "traditional"),
    ("Emma", "female", "traditional"),
    ("Florence", "female", "traditional"),
    ("Grace", "female", "traditional"),
    ("Helen", "female", "traditional"),
    ("Jane", "female", "traditional"),
    ("Louise", "female", "traditional"),
    ("Margaret", "female", "traditional"),
    ("Rose", "female", "traditional"),
    ("Rose", "female", "nature"),
    ("Victoria", "female", "traditional"),
    ("Winifred", "female", "traditional"),
    ("Aria", "female", "modern"),
    ("Aurora", "female", "modern"),
    ("Avery", "female", "modern"),
    ("Eloise", "female", "modern"),
    ("Everly", "female", "modern"),
    ("Freya", "female", "modern"),
    ("Harper", "female", "modern"),
    ("Indie", "female", "modern"),
    ("Luna", "female", "modern"),
    ("Maeve", "female", "modern"),
    ("Maya", "female", "modern"),
    ("Nora", "female", "modern"),
    ("Nova", "female", "modern"),
    ("Piper", "female", "modern"),
    ("Quinn", "female", "modern"),
    ("Riley", "female", "modern"),
    ("Sienna", "female", "modern"),
    ("Sloane", "female", "modern"),
    ("Thea", "female", "modern"),
    ("Zoe", "female", "modern"),
    ("Autumn", "female", "nature"),
    ("Brooke", "female", "nature"),
    ("Daisy", "female", "nature"),
    ("Dawn", "female", "nature"),
    ("Fern", "female", "nature"),
    ("Flora", "female", "nature"),
    ("Hazel", "female", "nature"),
    ("Holly", "female", "nature"),
    ("Iris", "female", "nature"),
    ("Jasmine", "female", "nature"),
    ("Laurel", "female", "nature"),
    ("Lily", "female", "nature"),
    ("Meadow", "female", "nature"),
    ("Poppy", "female", "nature"),
    ("River", "female", "nature"),
    ("Rowan", "female", "nature"),
    ("Rowan", "female", "modern"),
    ("Summer", "female", "nature"),
    ("Violet", "female", "nature"),
    ("Willow", "female", "nature"),
    ("Willow", "female", "modern"),
    ("Willa", "female", "nature"),
    ("Aaron", "male", "biblical"),
    ("Abraham", "male", "biblical"),
    ("Adam", "male", "biblical"),
    ("Andrew", "male", "biblical"),
    ("Benjamin", "male", "biblical"),
    ("Daniel", "male", "biblical"),
    ("David", "male", "biblical"),
    ("Elijah", "male", "biblical"),
    ("Isaac", "male", "biblical"),
    ("Isaiah", "male", "biblical"),
    ("Jacob", "male", "biblical"),
    ("James", "male", "biblical"),
    ("John", "male", "biblical"),
    ("Joseph", "male", "biblical"),
    ("Joshua", "male", "biblical"),
    ("Luke", "male", "biblical"),
    ("Matthew", "male", "biblical"),
    ("Moses", "male", "biblical"),
    ("Noah", "male", "biblical"),
    ("Noah", "male", "modern"),
    ("Paul", "male", "biblical"),
    ("Peter", "male", "biblical"),
    ("Samuel", "male", "biblical"),
    ("Solomon", "male", "biblical"),
    ("Thomas", "male", "biblical"),
    ("Albert", "male", "traditional"),
    ("Alfred", "male", "traditional"),
    ("Arthur", "male", "traditional"),
    ("Charles", "male", "traditional"),
    ("Edmund", "male", "traditional"),
    ("Edward", "male", "traditional"),
    ("Frederick", "male", "traditional"),
    ("George", "male", "traditional"),
    ("Harold", "male", "traditional"),
    ("Henry", "male", "traditional"),
    ("Hugh", "male", "traditional"),
    ("Lawrence", "male", "traditional"),
    ("Lionel", "male", "traditional"),
    ("Oscar", "male", "traditional"),
    ("Philip", "male", "traditional"),
    ("Richard", "male", "traditional"),
    ("Robert", "male", "traditional"),
    ("Theodore", "male", "traditional"),
    ("Walter", "male", "traditional"),
    ("William", "male", "traditional"),
    ("Arlo", "male", "modern"),
    ("Asher", "male", "modern"),
    ("Atlas", "male", "modern"),
    ("Bodhi", "male", "modern"),
    ("Cassian", "male", "modern"),
    ("Ellis", "male", "modern"),
    ("Ezra", "male", "modern"),
    ("Ezra", "male", "biblical"),
    ("Finn", "male", "modern"),
    ("Jax", "male", "modern"),
    ("Jude", "male", "modern"),
    ("Jude", "male", "biblical"),
    ("Kai", "male", "modern"),
    ("Leo", "male", "modern"),
    ("Liam", "male", "modern"),
    ("Luca", "male", "modern"),
    ("Milo", "male", "modern"),
    ("Nico", "male", "modern"),
    ("Oliver", "male", "modern"),
    ("Orion", "male", "modern"),
    ("Remy", "male", "modern"),
    ("Silas", "male", "modern"),
    ("Ash", "male", "nature"),
    ("Bay", "male", "nature"),
    ("Birch", "male", "nature"),
    ("Brook", "male", "nature"),
    ("Cedar", "male", "nature"),
    ("Cliff", "male", "nature"),
    ("Flint", "male", "nature"),
    ("Forest", "male", "nature"),
    ("Glen", "male", "nature"),
    ("Hawk", "male", "nature"),
    ("Heath", "male", "nature"),
    ("Moss", "male", "nature"),
    ("Oak", "male", "nature"),
    ("Pike", "male", "nature"),
    ("Reed", "male", "nature"),
    ("Ridge", "male", "nature"),
    ("River", "male", "nature"),
    ("Sage", "male", "nature"),
    ("Stone", "male", "nature"),
    ("Wolf", "male", "nature"),
)


@dataclass(frozen=True)
class BabyName:
    """One catalogue name and the styles it belongs to."""

    text: str
    gender: Gender
    styles: frozenset[Style]


class CatalogueError(BabyNameError):
    """The built-in catalogue is inconsistent."""


def all_names() -> tuple[BabyName, ...]:
    """Return every name, with styles merged when a name belongs to more than one."""
    return _ALL_NAMES


def list_styles() -> tuple[Style, ...]:
    """Return the style names in display order."""
    return STYLES


def _build() -> tuple[BabyName, ...]:
    grouped: dict[tuple[str, Gender], set[Style]] = {}
    for text, gender, style in _ENTRIES:
        if gender not in GENDERS:
            raise CatalogueError(f"unknown gender in catalogue: {gender}")
        if style not in STYLES:
            raise CatalogueError(f"unknown style in catalogue: {style}")
        if not text or not text[0].isalpha():
            raise CatalogueError(f"invalid catalogue name: {text!r}")
        grouped.setdefault((text, gender), set()).add(style)
    names = tuple(BabyName(text, gender, frozenset(styles)) for (text, gender), styles in grouped.items())
    for gender in GENDERS:
        for style in STYLES:
            matches = [name for name in names if name.gender == gender and style in name.styles]
            if len(matches) < 10:
                raise CatalogueError(f"{gender} {style} has {len(matches)} names; need at least 10")
    return names


_ALL_NAMES = _build()
