"""Configuration file loading with error handling."""

import json
import sys
from pathlib import Path
from dataclasses import dataclass


class ConfigError(Exception):
    """Raised for config file errors."""


@dataclass
class Config:
    """Default game configuration settings if config.json is missing/invalid"""

    lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    time: int = 90
    seed: int = 42


def load_config(path: str) -> Config:
    """Load a JSON config file, stripping full-line # comments."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        raise ConfigError(f"cannot read {path}")
    text = "\n".join(
        line for line in text.splitlines()
        if not line.lstrip().startswith("#")
    )
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ConfigError(
            f"{path}: invalid JSON at line {e.lineno}: {e.msg}"
        )
    if not isinstance(data, dict):
        raise ConfigError(f"{path}: file must be a valid JSON object")
    return build(data)


def build(data: dict[str, int]) -> Config:
    """Build config from data, with defaults and min checks"""
    return Config(
        lives=parse(data, "lives", 3, 1),
        points_per_pacgum=parse(data, "points_per_pacgum", 10, 0),
        points_per_super_pacgum=parse(
            data, "points_per_super_pacgum", 50, 0
        ),
        points_per_ghost=parse(data, "points_per_ghost", 200, 0),
        time=parse(data, "time", 90, 1),
        seed=parse(data, "seed", 42, 1),
    )


def parse(
    data: dict[str, int], key: str, default: int, minimum: int
) -> int:
    """Parse an int from data"""
    if key not in data:
        warn(f"{key} is missing, reverting to default {default}")
        return default
    value = data[key]
    # bool is a subclass of int, but a JSON true is not a number here.
    if isinstance(value, bool) or not isinstance(value, int):
        warn(f"{key} must be an integer, reverting to default {default}")
        return default
    if value < minimum:
        warn(f"{key} must be at least {minimum}, using {minimum}")
        return minimum
    return value


def warn(message: str) -> None:
    """Print a warning to stderr"""
    print(f"config: {message}", file=sys.stderr)
