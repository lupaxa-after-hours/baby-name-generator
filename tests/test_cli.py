"""Command-line interface."""

from __future__ import annotations

import pytest

from lupaxa.baby_name_generator.cli import main


def test_default_print_is_ten_lines(capsys: pytest.CaptureFixture[str]) -> None:
    """The command prints ten names when count is omitted."""
    assert main(["--gender", "female", "--seed", "1"]) == 0
    lines = [line for line in capsys.readouterr().out.splitlines() if line]
    assert len(lines) == 10


def test_count_and_letter_filters(capsys: pytest.CaptureFixture[str]) -> None:
    """Count and letter flags reach the generator."""
    assert main(["--gender", "male", "--style", "biblical", "--starts-with", "j", "--count", "3", "--seed", "4"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 3
    assert all(line.casefold().startswith("j") for line in lines)


def test_exclude_letter(capsys: pytest.CaptureFixture[str]) -> None:
    """An excluded initial does not appear."""
    assert main(["--gender", "female", "--exclude-starts-with", "A", "--count", "5", "--seed", "5"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 5
    assert all(not line.casefold().startswith("a") for line in lines)


def test_styles_lists_the_catalogue(capsys: pytest.CaptureFixture[str]) -> None:
    """--styles prints the style names and does not generate."""
    assert main(["--styles"]) == 0
    assert capsys.readouterr().out.splitlines() == ["biblical", "modern", "nature", "traditional"]


def test_styles_rejects_generation_flags() -> None:
    """--styles is an inspection command."""
    with pytest.raises(SystemExit) as caught:
        main(["--styles", "--gender", "female"])
    assert caught.value.code == 2


def test_gender_is_required() -> None:
    """Generating names needs a gender."""
    with pytest.raises(SystemExit) as caught:
        main([])
    assert caught.value.code == 2


def test_empty_pool_returns_one(capsys: pytest.CaptureFixture[str]) -> None:
    """A filter with no names is a command error."""
    assert main(["--gender", "male", "--style", "biblical", "--starts-with", "q"]) == 1
    assert "baby-name-generator: error:" in capsys.readouterr().err
