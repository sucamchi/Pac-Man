"""Pygame window and event loop."""

import os
from pathlib import Path

from src.game import Game, GameState
from src.maze import Maze, SOLID, WALL_N, WALL_E, WALL_S, WALL_W
from src.highscore import Highscores, Score
from src.entities import Player, Blinky, Direction, SuperPacgum

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg  # noqa: E402, silence pygame banner

TITLE = "Pac-Man"
SIZE = 1000
FPS = 60
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLUE = (40, 40, 255)
RED = (230, 35, 55)
ORANGE = (255, 164, 0)
GOLD = (255, 205, 0)
DARK_BLUE = (12, 14, 35)
ASSETS = Path(__file__).parent / "../assets"
FONT = str(ASSETS / "fonts" / "PSTP.ttf")
ANIMATION_MS = 150
PLAYER_MOVE_MS = 230
GHOST_MOVE_MS = 300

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
        "down": ("ghosts/red/down/down1.png",
                 "ghosts/red/down/down2.png"),
        "left": ("ghosts/red/left/left1.png",
                 "ghosts/red/left/left2.png"),
        "right": ("ghosts/red/right/right1.png",
                  "ghosts/red/right/right2.png"),
        "up": ("ghosts/red/up/up1.png",
               "ghosts/red/up/up2.png"),
    },
    "pink": {
        "down": ("ghosts/pink/down/down1.png",
                 "ghosts/pink/down/down2.png"),
        "left": ("ghosts/pink/left/left1.png",
                 "ghosts/pink/left/left2.png"),
        "right": ("ghosts/pink/right/right1.png",
                  "ghosts/pink/right/right2.png"),
        "up": ("ghosts/pink/up/up1.png",
               "ghosts/pink/up/up2.png"),
    },
    "blue": {
        "down": ("ghosts/blue/down/down1.png",
                 "ghosts/blue/down/down2.png"),
        "left": ("ghosts/blue/left/left1.png",
                 "ghosts/blue/left/left2.png"),
        "right": ("ghosts/blue/right/right1.png",
                  "ghosts/blue/right/right2.png"),
        "up": ("ghosts/blue/up/up1.png",
               "ghosts/blue/up/up2.png"),
    },
    "yellow": {
        "down": ("ghosts/yellow/down/down1.png",
                 "ghosts/yellow/down/down2.png"),
        "left": ("ghosts/yellow/left/left1.png",
                 "ghosts/yellow/left/left2.png"),
        "right": ("ghosts/yellow/right/right1.png",
                  "ghosts/yellow/right/right2.png"),
        "up": ("ghosts/yellow/up/up1.png",
               "ghosts/yellow/up/up2.png"),
    },
    "scared": {
        "right": (
            "ghosts/scared/blue1.png",
            "ghosts/scared/blue2.png",
        ),
    },
    "flashing": {
        "right": ("ghosts/scared/blue1.png",
                  "ghosts/scared/white2.png",
                  "ghosts/scared/blue2.png",
                  "ghosts/scared/white1.png")
    }
}

KEY_DIRECTION: dict[int, Direction] = {
    pg.K_UP: Direction.NORTH,
    pg.K_RIGHT: Direction.EAST,
    pg.K_DOWN: Direction.SOUTH,
    pg.K_LEFT: Direction.WEST,
}

SPRITE_DIRECTION: dict[Direction, str] = {
    Direction.NONE: "right",
    Direction.NORTH: "up",
    Direction.EAST: "right",
    Direction.SOUTH: "down",
    Direction.WEST: "left",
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


def load_sprites(size: int,) -> dict[str, dict[str, list["pg.Surface"]]]:
    """Load and scale the board sprites once for this maze."""
    sprites: dict[str, dict[str, list["pg.Surface"]]] = {}
    for name, directions in SPRITE_FILES.items():
        sprites[name] = {}
        for direction, filenames in directions.items():
            sprites[name][direction] = []
            for filename in filenames:
                path = ASSETS / filename
                image = pg.image.load(str(path))
                image.set_colorkey(BLACK)  # make black transparent
                image = image.convert_alpha()
                sprites[name][direction].append(
                    pg.transform.scale(image, (size, size))
                )
    return sprites


def text(
    canvas: "pg.Surface", text: str, font: "pg.font.Font",
    color: tuple[int, int, int], y: int,
) -> None:
    """Render text centered horizontally at 'y' height."""
    image = font.render(text, True, color)
    canvas.blit(image, image.get_rect(center=(canvas.get_width() // 2, y)))


class Window:
    """Pygame window."""

    def __init__(self) -> None:
        pg.init()
        try:
            self.screen = pg.display.set_mode((SIZE, SIZE))
        except pg.error:
            pg.quit()
            raise SystemExit("error: cannot open a display")
        pg.display.set_caption(TITLE)

    def start(self, game: Game) -> None:
        """Show the menu and run the game in the same window."""
        try:
            highscores = Highscores("highscores.json")
            highscores.load()
            while True:
                game.return_to_menu()
                if not self.show_menu(highscores.entries):
                    return
                game.start()
                while game.state == GameState.PLAYING:
                    result = self.run(game.create_maze(), game)
                    if result is not True:
                        return
                if game.state in (GameState.GAME_OVER, GameState.VICTORY):
                    if not self.enter_name(highscores, game.score):
                        return
        finally:
            pg.quit()

    def enter_name(self, highscores: Highscores, score: int) -> bool:
        """Enter name for highscore, or skip with Escape."""
        clock = pg.time.Clock()
        font = pg.font.Font(FONT, 20)
        canvas = pg.Surface((800, 800))
        name = ""
        error = ""
        pg.key.start_text_input()
        try:
            while True:
                for event in pg.event.get():
                    if event.type == pg.QUIT:
                        return False
                    if event.type == pg.TEXTINPUT:
                        for char in event.text:
                            if (
                                len(name) < 10
                                and (char.isalnum() or char == " ")
                            ):
                                name += char
                                error = ""
                    elif event.type == pg.KEYDOWN:
                        if event.key == pg.K_ESCAPE:
                            return True
                        if event.key == pg.K_BACKSPACE:
                            name = name[:-1]
                            error = ""
                        elif event.key == pg.K_RETURN:
                            if not name.strip():
                                error = "ENTER A NAME"
                                continue
                            highscores.add(name.strip(), score)
                            highscores.save()
                            return True

                canvas.fill(BLACK)
                text(canvas, f"Final score: {score}", font, WHITE, 290)
                text(canvas, "ENTER YOUR NAME:", font, YELLOW, 350)
                text(canvas, name + "_", font, WHITE, 410)
                text(canvas, "ENTER: SAVE", font, WHITE, 470)
                text(canvas, "ESC: SKIP", font, WHITE, 510)
                if error:
                    text(canvas, error, font, RED, 550)
                pg.transform.smoothscale(canvas, (SIZE, SIZE), self.screen)
                pg.display.flip()
                clock.tick(FPS)
        finally:
            pg.key.stop_text_input()

    def show_menu(self, scores: list[Score]) -> bool:
        """Show the menu, highscores and instructions until play or exit."""
        clock = pg.time.Clock()
        title = pg.font.Font(FONT, 56)
        heading = pg.font.Font(FONT, 24)
        s_text = pg.font.Font(FONT, 18)
        canvas = pg.Surface((800, 800))
        options = ("PLAY", "HIGHSCORES", "INSTRUCTIONS", "EXIT")
        selected = 0
        page = "menu"

        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return False
                if event.type == pg.KEYDOWN:
                    if page != "menu":
                        if event.key == pg.K_ESCAPE:
                            page = "menu"
                    elif event.key == pg.K_UP:
                        selected = (selected - 1) % len(options)
                    elif event.key == pg.K_DOWN:
                        selected = (selected + 1) % len(options)
                    elif event.key in (pg.K_RETURN, pg.K_SPACE):
                        if selected == 0:
                            return True
                        elif selected == 1:
                            page = "highscores"
                        elif selected == 2:
                            page = "instructions"
                        else:
                            return False

            canvas.fill(BLACK)
            if page == "instructions":
                text(canvas, "INSTRUCTIONS", heading, YELLOW, 150)
                text(canvas, "ARROW KEYS: MOVE", s_text, WHITE, 240)
                text(canvas, "SPACE: PAUSE OR RESUME", s_text, WHITE, 290)
                text(canvas, "ESC: MENU WHEN PAUSED", s_text, WHITE, 340)
                text(canvas, "EAT ALL PACGUMS TO CLEAR A LEVEL",
                     s_text, WHITE, 410)
                text(canvas, "SUPER PACGUMS SCARE GHOSTS", s_text, WHITE, 460)
                text(canvas, "CLEAR 10 LEVELS TO WIN", s_text, WHITE, 510)
                text(canvas, "TIME RUNS OUT - GAME OVER", s_text, WHITE, 560)
                text(canvas, "ESC: BACK TO MENU", s_text, YELLOW, 680)
            elif page == "highscores":
                text(canvas, "HIGHSCORES", heading, YELLOW, 150)
                panel = pg.Rect(165, 210, 470, 380)
                pg.draw.rect(canvas, DARK_BLUE, panel, border_radius=12)
                pg.draw.rect(canvas, BLUE, panel, width=3, border_radius=12)
                if not scores:
                    text(canvas, "No scores yet", s_text, WHITE, 385)
                for index, entry in enumerate(scores[:10], start=1):
                    y = 235 + (index - 1) * 30
                    rank = s_text.render(f"{index:02}.", True, GOLD)
                    name = s_text.render(entry.name, True, WHITE)
                    score = s_text.render(f"{entry.score} pts", True, WHITE)
                    canvas.blit(rank, (200, y))
                    canvas.blit(name, (255, y))
                    canvas.blit(score, score.get_rect(topright=(600, y)))
                text(canvas, "ESC: BACK TO MENU", s_text, YELLOW, 680)
            else:
                banner = pg.Rect(110, 75, 580, 120)
                pg.draw.rect(canvas, RED, banner, border_radius=18)
                pg.draw.rect(canvas, ORANGE, banner.inflate(-12, -12),
                             border_radius=13)
                pg.draw.rect(canvas, BLACK, banner.inflate(-24, -24),
                             width=4, border_radius=8)
                text(canvas, TITLE.upper(), title, BLACK, 140)
                text(canvas, TITLE.upper(), title, YELLOW, 135)
                panel = pg.Rect(165, 350, 470, 280)
                pg.draw.rect(canvas, DARK_BLUE, panel, border_radius=12)
                pg.draw.rect(canvas, BLUE, panel, width=3, border_radius=12)
                for index, option in enumerate(options):
                    y = 400 + index * 60
                    color = YELLOW if index == selected else WHITE
                    label = heading.render(option, True, color)
                    canvas.blit(label, label.get_rect(midleft=(280, y)))
                    if index == selected:
                        pg.draw.polygon(canvas, YELLOW, [
                            (240, y - 10), (240, y + 10), (255, y)
                        ])

            pg.transform.smoothscale(canvas, (SIZE, SIZE), self.screen)
            pg.display.flip()
            clock.tick(FPS)

    def run(self, maze: Maze, game: Game) -> bool:
        """Draw the board and handle gameplay until the player leaves it."""
        clock = pg.time.Clock()
        font = pg.font.Font(FONT, 20)
        canvas = pg.Surface((800, 800))
        rows = len(maze.grid)
        columns = len(maze.grid[0])
        cell_size = min((canvas.get_width() - 48) / columns,
                        (canvas.get_height() - 120) / rows)
        left = (canvas.get_width() - columns * cell_size) / 2
        top = 96 + (canvas.get_height() - 120 - rows * cell_size) / 2
        wall = max(1, round(cell_size * 0.1))
        sprites = load_sprites(max(1, round(cell_size * 0.75)))
        lives = pg.transform.scale(sprites["pacman"]["right"][0], (32, 32))
        positions = spawn_positions(maze)
        occupied = set(positions)
        game.spawn_pacgums(maze, occupied)
        game.spawn_super_pacgums(positions[1:])
        player = Player(*positions[0], lives=game.lives)

        ghosts: dict[str, Blinky] = {
            "red": Blinky(*positions[1]),
            "pink": Blinky(*positions[2]),
            "blue": Blinky(*positions[3]),
            "yellow": Blinky(*positions[4]),
        }

        ghost_scatter_goals = {
            name: ghost.get_position()
            for name, ghost in ghosts.items()
        }
        ghost_previous_positions = {
            name: ghost.get_position()
            for name, ghost in ghosts.items()
        }
        ghost_move_started = {
            name: -GHOST_MOVE_MS
            for name in ghosts
        }

        directions: dict[str, str] = dict.fromkeys(
            ("pacman", "red", "pink", "blue", "yellow"), "right"
        )
        for name, ghost in ghosts.items():
            directions[name] = SPRITE_DIRECTION[ghost.direction]

        player_previous_position = player.get_position()
        move_started = -PLAYER_MOVE_MS
        playing_ms = 0
        animation_ms = 0
        previous_time = pg.time.get_ticks()
        # key press logic
        while True:
            now = pg.time.get_ticks()
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return False
                elif event.type == pg.KEYDOWN:
                    if game.state == GameState.PLAYING:
                        if event.key == pg.K_SPACE:
                            game.toggle_pause()
                        elif event.key in KEY_DIRECTION:
                            player.request_direction(KEY_DIRECTION[event.key])
                    elif game.state == GameState.PAUSED:
                        if event.key == pg.K_SPACE:
                            game.toggle_pause()
                        elif event.key == pg.K_ESCAPE:
                            game.return_to_menu()
                            return True
                    elif game.state in (
                        GameState.GAME_OVER, GameState.VICTORY
                    ):
                        if event.key in (pg.K_SPACE, pg.K_RETURN):
                            return True

            if game.state == GameState.PLAYING:
                playing_ms += now - previous_time
                animation_ms += now - previous_time
            previous_time = now
            current_time = playing_ms
            time_left = max(
                0,
                game.config.time - playing_ms // 1000,
            )
            if game.state == GameState.PLAYING and time_left == 0:
                game.game_over()
            if game.state == GameState.PLAYING:
                for name, ghost in ghosts.items():
                    ghost.update_phase(current_time, ghost_scatter_goals[name])

                elapsed = current_time - move_started

                if elapsed >= PLAYER_MOVE_MS:
                    position = player.get_position()
                    pacgum = game.pacgums.get(position)
                    if game.increase_score(position):
                        if isinstance(pacgum, SuperPacgum):
                            for ghost in ghosts.values():
                                ghost.frighten(current_time)
                        if not game.pacgums:
                            game.complete_level()
                            if game.state == GameState.PLAYING:
                                return True
                            continue
                    previous_position = player.get_position()

                    if player.move(maze):
                        player_previous_position = previous_position
                        move_started = current_time
                        directions["pacman"] = SPRITE_DIRECTION[
                            player.direction
                        ]

                for name, ghost in ghosts.items():
                    ghost_elapsed = current_time - ghost_move_started[name]
                    if ghost_elapsed >= GHOST_MOVE_MS:
                        previous_position = ghost.get_position()

                        ghost.select_goal({
                            "Chase": player.get_position(),
                            "Scatter": ghost_scatter_goals[name]
                        })

                        if ghost.select_movement(maze):
                            ghost_previous_positions[name] = previous_position
                            ghost_move_started[name] = current_time
                            directions[name] = SPRITE_DIRECTION[
                                ghost.direction
                            ]

            progress = min(
                1.0, (current_time - move_started) / PLAYER_MOVE_MS
            )
            previous_x, previous_y = player_previous_position
            target_x, target_y = player.get_position()
            player_draw_x = previous_x + (
                target_x - previous_x
            ) * progress
            player_draw_y = previous_y + (
                target_y - previous_y
            ) * progress

            canvas.fill(BLACK)

            for y, row in enumerate(maze.grid):
                for x, walls in enumerate(row):
                    x0 = round(left + x * cell_size)
                    x1 = round(left + (x + 1) * cell_size)
                    y0 = round(top + y * cell_size)
                    y1 = round(top + (y + 1) * cell_size)
                    if walls & WALL_N:
                        pg.draw.line(canvas, BLUE, (x0, y0), (x1, y0), wall)
                    if walls & WALL_E:
                        pg.draw.line(canvas, BLUE, (x1, y0), (x1, y1), wall)
                    if walls & WALL_S:
                        pg.draw.line(canvas, BLUE, (x0, y1), (x1, y1), wall)
                    if walls & WALL_W:
                        pg.draw.line(canvas, BLUE, (x0, y0), (x0, y1), wall)
                    if (x, y) in game.pacgums:
                        pacgum = game.pacgums[(x, y)]
                        center = (
                            round(left + (x + 0.5) * cell_size),
                            round(top + (y + 0.5) * cell_size)
                        )
                        radius = 0.07
                        if isinstance(pacgum, SuperPacgum):
                            radius = 0.15
                        pg.draw.circle(
                            canvas, WHITE, center,
                            max(1, round(cell_size * radius)),
                        )
            frame = animation_ms // ANIMATION_MS
            for name, (x, y) in zip(
                ("pacman", "red", "pink", "blue", "yellow"), positions
            ):
                if name in ghosts and ghosts[name].phase == "Fearful":
                    if ghosts[name].fear_until - current_time < 1500:
                        frames = sprites["flashing"]["right"]
                    else:
                        frames = sprites["scared"]["right"]
                else:
                    frames = sprites[name][directions[name]]
                image = frames[frame % len(frames)]
                draw_x = float(x)
                draw_y = float(y)
                if name == "pacman":
                    draw_x = player_draw_x
                    draw_y = player_draw_y
                elif name in ghosts:
                    ghost_progress = min(
                        1.0,
                        (current_time - ghost_move_started[name])
                        / GHOST_MOVE_MS
                    )
                    previous_x, previous_y = ghost_previous_positions[name]
                    target_x, target_y = ghosts[name].get_position()
                    draw_x = previous_x + (
                        target_x - previous_x
                    ) * ghost_progress
                    draw_y = previous_y + (
                        target_y - previous_y
                    ) * ghost_progress
                center = (round(left + (draw_x + 0.5) * cell_size),
                          round(top + (draw_y + 0.5) * cell_size))
                canvas.blit(image, image.get_rect(center=center))

            canvas.blit(font.render(f"Level: {game.level + 1}", True, WHITE),
                        (24, 16))
            canvas.blit(font.render(f"Time: {time_left}s", True, WHITE),
                        (24, 48))
            lives_text = font.render(f"\u00d7 {game.lives}", True, WHITE)
            lives_width = lives.get_width() + 8 + lives_text.get_width()
            lives_left = (canvas.get_width() - lives_width) // 2
            canvas.blit(
                lives, lives.get_rect(midleft=(lives_left, 40))
            )
            canvas.blit(
                lives_text,
                lives_text.get_rect(midleft=(lives_left + 40, 40)),
            )
            score_text = font.render(f"Score: {game.score}", True, WHITE)
            canvas.blit(
                score_text,
                score_text.get_rect(midright=(canvas.get_width() - 24, 40)),
            )
            if game.state == GameState.PAUSED:
                panel = pg.Rect(170, 300, 460, 220)
                pg.draw.rect(canvas, DARK_BLUE, panel, border_radius=12)
                pg.draw.rect(canvas, BLUE, panel, width=3, border_radius=12)
                text(canvas, "PAUSED", pg.font.Font(FONT, 40), YELLOW, 360)
                text(canvas, "SPACE: RESUME", font, WHITE, 420)
                text(canvas, "ESC: MAIN MENU", font, WHITE, 460)
            elif game.state in (GameState.GAME_OVER, GameState.VICTORY):
                panel = pg.Rect(170, 300, 460, 220)
                pg.draw.rect(canvas, DARK_BLUE, panel, border_radius=12)
                pg.draw.rect(canvas, RED, panel, width=3, border_radius=12)
                message = (
                    "VICTORY" if game.state == GameState.VICTORY
                    else "GAME OVER"
                )
                text(canvas, message, pg.font.Font(FONT, 40), YELLOW, 350)
                text(canvas, f"Final score: {game.score}", font, WHITE, 405)
                text(canvas, "Press SPACE", font, WHITE, 455)
            # update display
            pg.transform.smoothscale(canvas, (SIZE, SIZE), self.screen)
            pg.display.flip()
            clock.tick(FPS)
