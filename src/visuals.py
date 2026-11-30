"""Pygame window and event loop."""

import os
from pathlib import Path

from src.maze import Maze, SOLID, WALL_N, WALL_E, WALL_S, WALL_W

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg  # noqa: E402  # Silence pygame banner

TITLE = "Pac-Man"
WIDTH = 1080
HEIGHT = 1080
FPS = 60
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLUE = (40, 40, 255)
ASSETS = Path(__file__).parent / "../assets"
ANIMATION_MS = 200
SPRITE_FILES: dict[str, dict[str, tuple[str, ...]]] = {
    "pacman": {
        "down": ("pacman/down/1.png", "pacman/down/2.png",
                 "pacman/down/3.png", "pacman/down/2.png"),
        "left": ("pacman/left/1.png", "pacman/left/2.png",
                 "pacman/left/3.png", "pacman/left/2.png"),
        "right": ("pacman/right/1.png", "pacman/right/2.png",
                  "pacman/right/3.png", "pacman/right/2.png"),
        "up": ("pacman/up/1.png", "pacman/up/2.png",
               "pacman/up/3.png", "pacman/up/2.png"),
    },
    "red": {
        "down": ("ghosts/red/down/sprite-2-7.png",
                 "ghosts/red/down/sprite-2-8.png"),
        "left": ("ghosts/red/left/sprite-2-3.png",
                 "ghosts/red/left/sprite-2-4.png"),
        "right": ("ghosts/red/right/sprite-2-1.png",
                  "ghosts/red/right/sprite-2-2.png"),
        "up": ("ghosts/red/up/sprite-2-5.png",
               "ghosts/red/up/sprite-2-6.png"),
    },
    "pink": {
        "down": ("ghosts/pink/down/sprite-3-7.png",
                 "ghosts/pink/down/sprite-3-8.png"),
        "left": ("ghosts/pink/left/sprite-3-3.png",
                 "ghosts/pink/left/sprite-3-4.png"),
        "right": ("ghosts/pink/right/sprite-3-1.png",
                  "ghosts/pink/right/sprite-3-2.png"),
        "up": ("ghosts/pink/up/sprite-3-5.png",
               "ghosts/pink/up/sprite-3-6.png"),
    },
    "blue": {
        "down": ("ghosts/blue/down/sprite-4-9.png",
                 "ghosts/blue/down/sprite-4-10.png"),
        "left": ("ghosts/blue/left/sprite-4-5.png",
                 "ghosts/blue/left/sprite-4-6.png"),
        "right": ("ghosts/blue/right/sprite-4-3.png",
                  "ghosts/blue/right/sprite-4-4.png"),
        "up": ("ghosts/blue/up/sprite-4-7.png",
               "ghosts/blue/up/sprite-4-8.png"),
    },
    "yellow": {
        "down": ("ghosts/yellow/down/sprite-6-7.png",
                 "ghosts/yellow/down/sprite-6-8.png"),
        "left": ("ghosts/yellow/left/sprite-6-3.png",
                 "ghosts/yellow/left/sprite-6-4.png"),
        "right": ("ghosts/yellow/right/sprite-6-1.png",
                  "ghosts/yellow/right/sprite-6-2.png"),
        "up": ("ghosts/yellow/up/sprite-6-5.png",
               "ghosts/yellow/up/sprite-6-6.png"),
    },
}


def spawn_positions(maze: Maze) -> list[tuple[int, int]]:
    """Choose distinct corridor cells for Pac-Man and the four ghosts."""
    rows = len(maze.grid)
    columns = len(maze.grid[0])
    available = [
        (x, y) for y, row in enumerate(maze.grid)
        for x, walls in enumerate(row) if walls != SOLID
    ]
    targets = [
        ((columns - 1) / 2, (rows - 1) / 2),
        (0, 0), (columns - 1, 0),
        (0, rows - 1), (columns - 1, rows - 1),
    ]
    positions = []
    for tx, ty in targets:
        position = min(
            available, key=lambda cell: (cell[0] - tx) ** 2
            + (cell[1] - ty) ** 2,
        )
        positions.append(position)
        available.remove(position)
    return positions


def load_sprites(
    size: int,
) -> dict[str, dict[str, list["pg.Surface"]]]:
    """Load and scale the board sprites once for this maze."""
    sprites: dict[str, dict[str, list["pg.Surface"]]] = {}
    for name, directions in SPRITE_FILES.items():
        sprites[name] = {}
        for direction, filenames in directions.items():
            sprites[name][direction] = []
            for filename in filenames:
                path = ASSETS / filename
                try:
                    image = pg.image.load(str(path)).convert_alpha()
                except (OSError, pg.error) as error:
                    raise SystemExit(
                        f"error: cannot load sprite {path}: {error}"
                    )
                if name in ("red", "pink", "blue", "yellow"):
                    image.set_colorkey(BLACK)
                sprites[name][direction].append(
                    pg.transform.scale(image, (size, size))
                )
    return sprites


class Pygame:
    """Pygame window."""

    def run(self, maze: Maze) -> None:
        """Open the window and block until it closes."""
        pg.init()
        try:
            screen = pg.display.set_mode((WIDTH, HEIGHT))
        except pg.error:
            raise SystemExit("error: cannot open a display")
        pg.display.set_caption(TITLE)
        clock = pg.time.Clock()
        font = pg.font.Font(None, 32)
        rows = len(maze.grid)
        columns = len(maze.grid[0])
        cell_size = min((WIDTH - 48) / columns, (HEIGHT - 120) / rows)
        left = (WIDTH - columns * cell_size) / 2
        top = 96 + (HEIGHT - 120 - rows * cell_size) / 2
        wall = max(1, round(cell_size * 0.1))
        sprites = load_sprites(max(1, round(cell_size * 0.75)))
        positions = spawn_positions(maze)
        occupied = set(positions)
        directions = dict.fromkeys(
            ("pacman", "red", "pink", "blue", "yellow"), "right"
        )

        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        return
                    if event.key == pg.K_UP:
                        directions["pacman"] = "up"
                    elif event.key == pg.K_DOWN:
                        directions["pacman"] = "down"
                    elif event.key == pg.K_LEFT:
                        directions["pacman"] = "left"
                    elif event.key == pg.K_RIGHT:
                        directions["pacman"] = "right"

            screen.fill(BLACK)
            for y, row in enumerate(maze.grid):
                for x, walls in enumerate(row):
                    x0 = round(left + x * cell_size)
                    x1 = round(left + (x + 1) * cell_size)
                    y0 = round(top + y * cell_size)
                    y1 = round(top + (y + 1) * cell_size)

                    if walls & WALL_N:
                        pg.draw.line(screen, BLUE, (x0, y0), (x1, y0), wall)
                    if walls & WALL_E:
                        pg.draw.line(screen, BLUE, (x1, y0), (x1, y1), wall)
                    if walls & WALL_S:
                        pg.draw.line(screen, BLUE, (x0, y1), (x1, y1), wall)
                    if walls & WALL_W:
                        pg.draw.line(screen, BLUE, (x0, y0), (x0, y1), wall)
                    if walls != SOLID and (x, y) not in occupied:
                        center = (round(left + (x + 0.5) * cell_size),
                                  round(top + (y + 0.5) * cell_size))
                        pg.draw.circle(
                            screen, WHITE, center,
                            max(1, round(cell_size * 0.07)),
                        )

            frame = pg.time.get_ticks() // ANIMATION_MS
            for name, (x, y) in zip(
                ("pacman", "red", "pink", "blue", "yellow"), positions
            ):
                frames = sprites[name][directions[name]]
                image = frames[frame % len(frames)]
                center = (round(left + (x + 0.5) * cell_size),
                          round(top + (y + 0.5) * cell_size))
                screen.blit(image, image.get_rect(center=center))

            screen.blit(font.render(TITLE, True, YELLOW), (24, 24))
            pg.display.flip()
            clock.tick(FPS)
