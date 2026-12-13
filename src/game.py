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

    def create_maze(self) -> Maze:
        """Create the maze for the current level."""
        return Maze(self.config.levels[self.level])
