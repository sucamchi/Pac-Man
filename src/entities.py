"""Characters: Player and Phantoms"""
from enum import Enum
from .maze import Maze, WALL_N, WALL_E, WALL_S, WALL_W


class Direction(Enum):
    """Represent the possible movement directions."""

    NONE = (0, 0)
    NORTH = (0, -1)
    EAST = (1, 0)
    SOUTH = (0, 1)
    WEST = (-1, 0)


DIRECTION_WALL: dict[Direction, int] = {
    Direction.NONE: 0,
    Direction.NORTH: WALL_N,
    Direction.EAST: WALL_E,
    Direction.SOUTH: WALL_S,
    Direction.WEST: WALL_W,
}  # Transform a direction into a wall mask


class Entity:
    """Base class for all game entities."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize the entity position."""
        self.x: int = x
        self.y: int = y

    def get_position(self) -> tuple[int, int]:
        """Return the current entity position."""
        return (self.x, self.y)

    def set_position(self, x: int, y: int) -> None:
        """Update the entity position."""
        self.x = x
        self.y = y


class Pacgum(Entity):
    """Represent a regular pacgum."""

    def __init__(self, x: int, y: int, points: int) -> None:
        """Initialize the pacgum."""
        super().__init__(x, y)
        self.points: int = points


class SuperPacgum(Entity):
    """Represent a super pacgum"""

    def __init__(self, x: int, y: int, points: int) -> None:
        """Inititalize the super pacgum"""
        super().__init__(x, y)
        self.points: int = points


class MobileEntity(Entity):
    """Base class for entities that can move."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize a mobile entity."""
        super().__init__(x, y)
        self.direction: Direction = Direction.NONE

    def set_direction(self, direction: Direction) -> None:
        """Set the movement direction."""
        self.direction = direction

    def get_next_position(self) -> tuple[int, int]:
        """Calculate the next position."""
        dx, dy = self.direction.value
        return (self.x + dx, self.y + dy)

    def move(self, maze: Maze) -> bool:
        """Move the entity if the destination is accessible."""
        current = self.get_position()
        destination = self.get_next_position()
        wall = DIRECTION_WALL[self.direction]

        if not maze.can_move(current, destination, wall):
            return False

        self.set_position(*destination)
        return True


class Player(MobileEntity):
    """Represent the player-controlled entity."""

    def __init__(self, x: int, y: int, lives: int = 3) -> None:
        """Initialize the player."""
        super().__init__(x, y)
        self.lives: int = lives
        self.requested_direction: Direction = Direction.NONE

    def request_direction(self, direction: Direction) -> None:
        """Store the requested movement direction."""
        self.requested_direction = direction

    def move(self, maze: Maze) -> bool:
        """Try the requested direction before the current direction."""
        if (self.requested_direction != Direction.NONE and
           self.requested_direction != self.direction):
            previous_direction = self.direction
            self.set_direction(self.requested_direction)

            if super().move(maze):
                return True

            self.set_direction(previous_direction)

        return super().move(maze)


class Ghost(MobileEntity):
    """Represent an autonomous ghost."""

    def __init__(self, x: int, y: int) -> None:
        """Initialize the ghost."""
        super().__init__(x, y)
        self.edible: bool = False
