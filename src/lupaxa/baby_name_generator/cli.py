"""Command-line interface for lupaxa.baby_name_generator."""

from __future__ import annotations

import argparse
import os
import random
import sys
from collections.abc import Sequence

from lupaxa.baby_name_generator.catalogue import GENDERS, STYLES, list_styles
from lupaxa.baby_name_generator.exceptions import BabyNameError
from lupaxa.baby_name_generator.generator import generate_names
from lupaxa.baby_name_generator.version import get_version


def build_parser() -> argparse.ArgumentParser:
    """Return the baby-name-generator argument parser."""
    parser = argparse.ArgumentParser(prog="baby-name-generator", description="Suggest baby names by gender, style, and starting letter.")
    parser.add_argument("--version", action="version", version=f"baby-name-generator {get_version()}")
    parser.add_argument("--styles", action="store_true", help="List styles and exit.")
    parser.add_argument("--gender", choices=GENDERS, default=argparse.SUPPRESS, help="female or male. Required when generating names.")
    parser.add_argument("--style", choices=STYLES, default=argparse.SUPPRESS, help="Limit names to one style.")
    parser.add_argument("--starts-with", type=_letter, default=argparse.SUPPRESS, help="Keep names that start with this letter.")
    parser.add_argument("--exclude-starts-with", type=_letter, default=argparse.SUPPRESS, help="Drop names that start with this letter.")
    parser.add_argument("--count", type=_positive_int, default=argparse.SUPPRESS, help="How many names to print. The default is 10.")
    parser.add_argument("--seed", type=int, default=argparse.SUPPRESS, help="Integer seed for a repeatable result.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    try:
        return _run(argv)
    except KeyboardInterrupt:
        print("baby-name-generator: error: interrupted", file=sys.stderr)
        return 130
    except BrokenPipeError:
        return _silence_broken_pipe()
    except BabyNameError as exc:
        print(f"baby-name-generator: error: {exc}", file=sys.stderr)
        return 1


def _run(argv: Sequence[str] | None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.styles:
        _reject_generation_flags(parser, args)
        for style_name in list_styles():
            print(style_name)
        return 0
    gender = getattr(args, "gender", None)
    if gender is None:
        parser.error("--gender is required")
    count = getattr(args, "count", 10)
    seed = getattr(args, "seed", None)
    names = generate_names(
        count,
        gender=gender,
        style=getattr(args, "style", None),
        starts_with=getattr(args, "starts_with", None),
        exclude_starts_with=getattr(args, "exclude_starts_with", None),
        rng=random.Random(seed) if seed is not None else None,
    )
    for name in names:
        print(name)
    return 0


def _reject_generation_flags(parser: argparse.ArgumentParser, args: argparse.Namespace) -> None:
    flags = (
        ("gender", "--gender"),
        ("style", "--style"),
        ("starts_with", "--starts-with"),
        ("exclude_starts_with", "--exclude-starts-with"),
        ("count", "--count"),
        ("seed", "--seed"),
    )
    present = [label for name, label in flags if hasattr(args, name)]
    if present:
        parser.error("--styles cannot be combined with generation options")


def _letter(value: str) -> str:
    if len(value) != 1 or not value.isalpha():
        raise argparse.ArgumentTypeError("letter must be a single letter")
    return value.casefold()


def _positive_int(value: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("count must be an integer") from exc
    if number < 1:
        raise argparse.ArgumentTypeError("count must be a positive integer")
    return number


def _silence_broken_pipe() -> int:
    """Point stdout at ``/dev/null`` so process shutdown does not raise again."""
    try:
        fd = sys.stdout.fileno()
    except (AttributeError, OSError, ValueError):
        return 0
    try:
        devnull = os.open(os.devnull, os.O_WRONLY)
    except OSError:
        return 0
    try:
        os.dup2(devnull, fd)
    except OSError:
        return 0
    finally:
        os.close(devnull)
    return 0
