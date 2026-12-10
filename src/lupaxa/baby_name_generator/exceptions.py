"""Public exceptions for the baby name generator."""

from __future__ import annotations


class BabyNameError(Exception):
    """Base application error."""


class InvalidOptionError(BabyNameError, ValueError):
    """Invalid API options or incompatible combinations."""


class UnknownStyleError(InvalidOptionError):
    """Style is not one of the catalogue styles."""


class EmptyNamePoolError(BabyNameError):
    """No names are available for the selected options."""
