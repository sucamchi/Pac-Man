"""Game state and logic"""

from src.config import Config
from src.highscore import Highscores
from src.visuals import Pygame
from src.maze import Maze


class Game:
    """Hold the running game state"""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.score = 0
        self.lives = config.lives
        self.level = 0

    def run(self) -> None:
        """Show the menu before starting the game."""
        highscores = Highscores(self.config.highscore_filename)
        highscores.load()
        window = Pygame()
        if window.show_menu(highscores.entries):
            maze = Maze(self.config.levels[self.level])
            window.run(maze, self)
