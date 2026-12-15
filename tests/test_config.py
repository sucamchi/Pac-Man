"""Tests for the config loader."""

import json
from pathlib import Path

import pytest

from src.config import build, load_config


def test_missing_keys_get_defaults(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "config.json"
    path.write_text("{}", encoding="utf-8")
    config = load_config(str(path))
    assert config.lives == 3
    assert config.level_max_time == 90
    assert config.seed == 42
    warnings = capsys.readouterr().err
    assert "config: lives is missing, reverting to default 3\n" in warnings
    assert "config: highscore_filename is missing, reverting to highscores.json\n" in warnings
    assert "levels" not in warnings


def test_comments_are_ignored(tmp_path: Path) -> None:
    path = tmp_path / "config.json"
    path.write_text('# note\n{"lives": 5}\n', encoding="utf-8")
    assert load_config(str(path)).lives == 5


def test_bad_values_are_clamped(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Invalid values are pushed to the nearest valid value."""
    path = tmp_path / "config.json"
    path.write_text(
        json.dumps({"lives": 0, "level_max_time": 0, "seed": -1,
                    "unknown": True}),
        encoding="utf-8",
    )
    config = load_config(str(path))
    assert config.lives == 1
    assert config.level_max_time == 1
    assert config.seed == 1
    warnings = capsys.readouterr().err
    assert "config: lives must be at least 1, using 1\n" in warnings
    assert "config: level_max_time must be at least 1, using 1\n" in warnings
    assert "config: seed must be at least 1, using 1\n" in warnings


def test_unknown_level_keys_are_ignored(capsys: pytest.CaptureFixture[str]) -> None:
    config = build({
        "highscore_filename": "scores.json",
        "lives": 3,
        "points_per_pacgum": 10,
        "points_per_super_pacgum": 50,
        "points_per_ghost": 200,
        "level_max_time": 90,
        "seed": 42,
        "level": None,
        "levels": [{"width": 1}] * 20,
        "unknown": True,
    })
    assert config.seed == 42
    assert capsys.readouterr().err == ""


def test_invalid_types_warn_and_use_defaults(
    capsys: pytest.CaptureFixture[str],
) -> None:
    config = build({"lives": True, "highscore_filename": ""})
    assert config.lives == 3
    assert config.highscore_filename == "highscores.json"
    warnings = capsys.readouterr().err
    assert "config: lives must be an integer, reverting to default 3\n" in warnings
    assert (
        "config: highscore_filename must be a non-empty string, "
        "reverting to highscores.json\n"
    ) in warnings


def test_zero_seed_is_clamped(capsys: pytest.CaptureFixture[str]) -> None:
    assert build({"seed": 0}).seed == 1
    assert "config: seed must be at least 1, using 1\n" in capsys.readouterr().err
