"""Tests for board sprite placement and rendering."""

from pathlib import Path

import pygame as pg
import pytest

from src.config import LevelConfig
from src.maze import Maze, SOLID
from src.visuals import HEIGHT, WIDTH, Pygame, load_sprites, spawn_positions


@pytest.mark.parametrize("size,seed", [(7, 42), (21, 42), (21, 123)])
def test_spawn_positions_are_distinct_corridors(size: int, seed: int) -> None:
    maze = Maze(LevelConfig(width=size, height=size, seed=seed))
    positions = spawn_positions(maze)

    assert len(set(positions)) == 5
    assert all(maze.grid[y][x] != SOLID for x, y in positions)


def test_loads_sprites_for_every_direction(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    pg.init()
    try:
        pg.display.set_mode((1, 1))
        sprites = load_sprites(16)

        assert all(
            set(directions) == {"down", "left", "right", "up"}
            for directions in sprites.values()
        )
        assert all(
            len(frames) in (2, 4)
            for directions in sprites.values()
            for frames in directions.values()
        )
    finally:
        pg.quit()


def test_board_renders_animated_sprites_and_dots(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    monkeypatch.chdir(tmp_path)
    maze = Maze(LevelConfig(seed=42))
    positions = spawn_positions(maze)
    frames: list[pg.Surface] = []
    events = iter([[], [], [pg.event.Event(pg.QUIT)]])
    ticks = iter([0, 200])
    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    monkeypatch.setattr(pg.time, "get_ticks", lambda: next(ticks))
    monkeypatch.setattr(
        pg.display, "flip",
        lambda: frames.append(pg.display.get_surface().copy()),
    )
    try:
        Pygame().run(maze)
        assert len(frames) == 2
        rows = len(maze.grid)
        columns = len(maze.grid[0])
        cell_size = min((WIDTH - 48) / columns, (HEIGHT - 120) / rows)
        left = (WIDTH - columns * cell_size) / 2
        top = 96 + (HEIGHT - 120 - rows * cell_size) / 2
        for x, y in positions:
            rect = pg.Rect(0, 0, round(cell_size * 0.75),
                           round(cell_size * 0.75))
            rect.center = (round(left + (x + 0.5) * cell_size),
                           round(top + (y + 0.5) * cell_size))
            assert pg.image.tobytes(frames[0].subsurface(rect), "RGB") != (
                pg.image.tobytes(frames[1].subsurface(rect), "RGB")
            )
        x, y = next(
            (x, y) for y, row in enumerate(maze.grid)
            for x, walls in enumerate(row)
            if walls != SOLID and (x, y) not in positions
        )
        center = (round(left + (x + 0.5) * cell_size),
                  round(top + (y + 0.5) * cell_size))
        assert frames[0].get_at(center)[:3] == (255, 255, 255)
    finally:
        pg.quit()
