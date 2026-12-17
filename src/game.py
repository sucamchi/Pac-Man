"""Game state and logic"""

from enum import Enum

from src.config import Config
from src.maze import Maze


class GameState(str, Enum):
    """Enum for game states."""

    MENU = "MENU"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    GAME_OVER = "GAME_OVER"


class Game:
    """Hold the running game state"""

    def __init__(self, config: Config) -> None:
        self.config = config
        self.score = 0
        self.lives = config.lives
        self.level = 0
        self.level_count = 10
        self.state = GameState.MENU

    def start(self) -> None:
        """Start or restart a game."""
        self.score = 0
        self.lives = self.config.lives
        self.level = 0
        self.state = GameState.PLAYING

    def pause(self) -> None:
        """Pause the game if it is running."""
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED

    def resume(self) -> None:
        """Resume the game if it is paused."""
        if self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def toggle_pause(self) -> None:
        """Switch between playing and paused."""
        if self.state == GameState.PLAYING:
            self.pause()
        elif self.state == GameState.PAUSED:
            self.resume()

    def return_to_menu(self) -> None:
        """Leave play and return to the menu."""
        self.state = GameState.MENU

    def game_over(self) -> None:
        """End the game."""
        self.state = GameState.GAME_OVER

    def lose_life(self) -> None:
        """Remove one life and end the game when none remain."""
        if self.state != GameState.PLAYING:
            return
        self.lives = max(0, self.lives - 1)
        if self.lives == 0:
            self.game_over()

    def create_maze(self) -> Maze:
        """Create the maze for the current level.
        Uses seed 42 for first level only, random after."""
        return Maze(self.config.seed if self.level == 0 else 0)
