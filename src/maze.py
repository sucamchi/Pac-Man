"""File for mazegenerator implementation"""

from mazegenerator import MazeGenerator

WALL_N = 1
WALL_E = 2
WALL_S = 4
WALL_W = 8
SOLID = 15  # all four walls closed for 42 pattern.

OPPOSITE_WALL: dict[int, int] = {
    WALL_N: WALL_S,
    WALL_E: WALL_W,
    WALL_S: WALL_N,
    WALL_W: WALL_E,
}  # Opposite wall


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

    def is_inside(self, x: int, y: int) -> bool:
        """Check whether a position is inside the maze."""
        return (0 <= y < len(self.grid) and 0 <= x < len(self.grid[y]))

    def can_move(self, current: tuple[int, int],
                 destination: tuple[int, int], wall: int) -> bool:
        """Check whether movement between two cells is possible."""
        x, y = current
        next_x, next_y = destination

        if wall not in OPPOSITE_WALL:
            return False

        if not self.is_inside(x, y):
            return False

        if not self.is_inside(next_x, next_y):
            return False

        if self.grid[y][x] & wall:
            return False

        if self.grid[next_y][next_x] & OPPOSITE_WALL[wall]:
            return False

        return True
