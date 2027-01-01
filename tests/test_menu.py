"""Tests for the main menu and its high scores."""

import json
from pathlib import Path

import pygame as pg
import pytest

from src.config import Config
from src.entities import Blinky
from src.game import Game
from src.highscore import Highscores, Score
from src.visuals import SIZE, Window


def window_point(x: int, y: int) -> tuple[int, int]:
    """Map a menu layout point to the scaled game window."""
    return (round(x * SIZE / 800), round(y * SIZE / 800))


def test_load_highscores_sorts_and_skips_invalid_entries(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "scores.json"
    entries = [{"name": f"Player {i}", "score": i} for i in range(12)]
    entries += [
        {"name": "Bad!", "score": 200},
        {"name": "Player", "score": True},
        {"name": "Player", "score": -1},
    ]
    path.write_text(json.dumps(entries), encoding="utf-8")
    scores = Highscores(str(path))

    scores.load()

    assert [(entry.name, entry.score) for entry in scores.entries] == [
        (f"Player {i}", i) for i in range(11, 1, -1)
    ]
    assert "invalid entry" in capsys.readouterr().err


def test_missing_and_invalid_score_files(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "scores.json"
    scores = Highscores(str(path))
    scores.load()
    assert scores.entries == []
    assert capsys.readouterr().err == ""

    path.write_text("{", encoding="utf-8")
    scores.load()
    assert scores.entries == []
    assert "cannot read" in capsys.readouterr().err

    path.write_text("{}", encoding="utf-8")
    scores.load()
    assert scores.entries == []
    assert "must contain a list" in capsys.readouterr().err


@pytest.mark.parametrize(
    "event, expected",
    [
        (pg.event.Event(pg.KEYDOWN, key=pg.K_RETURN), True),
        (pg.event.Event(pg.KEYDOWN, key=pg.K_SPACE), True),
        (pg.event.Event(pg.QUIT), False),
    ],
)
def test_menu_controls_and_rendering(
    monkeypatch: pytest.MonkeyPatch, event: pg.event.Event, expected: bool
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    events = iter([[], [event]])
    frames: list[pg.Surface] = []
    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    monkeypatch.setattr(
        pg.display, "flip",
        lambda: frames.append(pg.display.get_surface().copy()),
    )
    try:
        assert Window().show_menu([Score("PLAYER", 1110)]) is expected
        assert len(frames) == 1
        assert frames[0].get_at(window_point(112, 135))[:3] == pytest.approx(
            (230, 35, 55), abs=3
        )
        assert frames[0].get_at(window_point(166, 500))[:3] == pytest.approx(
            (40, 40, 255), abs=3
        )
    finally:
        pg.quit()


def test_escape_does_not_close_menu(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    events = iter([
        [pg.event.Event(pg.KEYDOWN, key=pg.K_ESCAPE)],
        [pg.event.Event(pg.KEYDOWN, key=pg.K_RETURN)],
    ])
    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    try:
        assert Window().show_menu([]) is True
    finally:
        pg.quit()


def test_board_updates_ghosts(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    events = iter([[], [pg.event.Event(pg.QUIT)]])
    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    updated: list[Blinky] = []

    def select_movement(ghost: Blinky, maze: object) -> bool:
        updated.append(ghost)
        return False

    monkeypatch.setattr(Blinky, "select_movement", select_movement)
    game = Game(Config())
    game.start()
    try:
        assert Window().run(game.create_maze(), game) is False
        assert len(updated) == 4
        assert len(set(updated)) == 4
    finally:
        pg.quit()


def test_game_starts_only_after_menu_accepts(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    monkeypatch.chdir(tmp_path)
    path = tmp_path / "highscores.json"
    path.write_text('[{"name": "PLAYER", "score": 1110}]', encoding="utf-8")
    seen: list[tuple[str, int]] = []
    games: list[tuple[object, Game]] = []
    start = False

    def show_menu(_window: Window, scores: list[Score]) -> bool:
        seen.extend((entry.name, entry.score) for entry in scores)
        return start

    monkeypatch.setattr(Window, "show_menu", show_menu)
    monkeypatch.setattr(
        Window, "run", lambda _window, maze, game: games.append((maze, game))
    )
    game = Game(Config())

    Window().start(game)
    assert seen == [("PLAYER", 1110)]
    assert not games
    assert not pg.get_init()
    start = True
    Window().start(game)
    assert len(games) == 1
    assert games[0][1] is game
    assert not pg.get_init()


def test_fake_highscores_load_and_render(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    monkeypatch.chdir(tmp_path)
    (tmp_path / "highscores.json").write_text(json.dumps([
        {"name": "PAC MAN", "score": 450},
        {"name": "BLINKY", "score": 1200},
        {"name": "PINKY", "score": 0},
    ]), encoding="utf-8")
    events = iter([
        [pg.event.Event(pg.KEYDOWN, key=pg.K_DOWN),
         pg.event.Event(pg.KEYDOWN, key=pg.K_SPACE)],
        [pg.event.Event(pg.QUIT)],
    ])
    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    rendered: list[str] = []
    font_factory = pg.font.Font

    class RecordingFont:
        def __init__(self, size: int) -> None:
            self.font = font_factory(None, size)

        def render(
            self, text: str, antialias: bool, color: tuple[int, int, int]
        ) -> pg.Surface:
            rendered.append(text)
            return self.font.render(text, antialias, color)

    window = Window()
    monkeypatch.setattr(pg.font, "Font", lambda _name,
                        size: RecordingFont(size))
    window.start(Game(Config()))

    entries = [
        text for text in rendered
        if text in {"BLINKY", "PAC MAN", "PINKY",
                    "1200 pts", "450 pts", "0 pts"}
    ]
    assert entries == [
        "BLINKY", "1200 pts", "PAC MAN", "450 pts", "PINKY", "0 pts"
    ]


def test_window_closes_on_game_error(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(Window, "show_menu", lambda _window, _scores: True)

    def fail(_game: Game) -> None:
        raise RuntimeError("maze failed")

    monkeypatch.setattr(Game, "create_maze", fail)
    game = Game(Config())
    with pytest.raises(RuntimeError, match="maze failed"):
        Window().start(game)
    assert not pg.get_init()


def test_enter_transitions_from_menu_to_board(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    monkeypatch.chdir(tmp_path)
    events = iter([
        [], [pg.event.Event(pg.KEYDOWN, key=pg.K_RETURN)],
        [pg.event.Event(pg.KEYDOWN, key=pg.K_ESCAPE)],
        [pg.event.Event(pg.QUIT)],
    ])
    frames: list[pg.Surface] = []
    set_modes: list[tuple[int, int]] = []
    set_mode = pg.display.set_mode
    displays: list[pg.Surface] = []

    def open_display(size: tuple[int, int]) -> pg.Surface:
        set_modes.append(size)
        return set_mode(size)

    def capture_frame() -> None:
        display = pg.display.get_surface()
        displays.append(display)
        frames.append(display.copy())

    monkeypatch.setattr(pg.event, "get", lambda: next(events))
    monkeypatch.setattr(pg.display, "set_mode", open_display)
    monkeypatch.setattr(pg.display, "flip", capture_frame)
    try:
        game = Game(Config())
        Window().start(game)
        assert len(frames) == 2
        assert set_modes == [(SIZE, SIZE)]
        assert displays[0] is displays[1]
        assert not pg.get_init()
        assert frames[0].get_at(window_point(112, 135))[:3] == pytest.approx(
            (230, 35, 55), abs=3
        )
        assert frames[1].get_at(window_point(112, 135))[:3] != pytest.approx(
            (230, 35, 55), abs=3
        )
    finally:
        pg.quit()
