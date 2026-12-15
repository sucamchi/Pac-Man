"""Game state and logic"""

from src.config import Config
from src.maze import Maze


class Game:
    """Hold the running game state"""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.score = 0
        self.lives = config.lives
        self.level = 0
        self.level_count = 10

    def create_maze(self) -> Maze:
        """Create the maze for the current level.
        Uses seed 42 for first level only, random after."""
        return Maze(self.config.seed if self.level == 0 else 0)
