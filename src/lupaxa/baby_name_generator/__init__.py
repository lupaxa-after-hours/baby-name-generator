"""Suggest baby names by gender, style, and starting letter."""

from __future__ import annotations

from .catalogue import GENDERS, STYLES, BabyName, Gender, Style, all_names, list_styles
from .exceptions import BabyNameError, EmptyNamePoolError, InvalidOptionError, UnknownStyleError
from .generator import generate_names
from .version import __version__, get_version

__all__ = [
    "BabyName",
    "BabyNameError",
    "EmptyNamePoolError",
    "GENDERS",
    "Gender",
    "InvalidOptionError",
    "STYLES",
    "Style",
    "UnknownStyleError",
    "__version__",
    "all_names",
    "generate_names",
    "get_version",
    "list_styles",
]
