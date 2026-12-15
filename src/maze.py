"""File for mazegenerator implementation"""

from mazegenerator import MazeGenerator

WALL_N = 1
WALL_E = 2
WALL_S = 4
WALL_W = 8
SOLID = 15  # all four walls closed for 42 pattern.


class Maze:
    """One level maze built by mazegenerator"""

    def __init__(self, seed: int) -> None:
        generator = MazeGenerator(
            size=(15, 15),
            perfect=False,
            seed=seed
        )
        self.grid = generator.maze
        self.entry = generator.maze_entry
        self.exit = generator.maze_exit
