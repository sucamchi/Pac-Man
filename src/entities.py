"""Characters: Player and Ghosts"""
from enum import Enum
from .maze import Maze, WALL_N, WALL_E, WALL_S, WALL_W
from abc import ABC, abstractmethod
from typing import Any
from collections import deque
from random import choice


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


class Ghost(MobileEntity, ABC):
    """Represent an autonomous ghost."""

    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y)
        self.phase: str = "Scatter"
        self.phase_started: int = 0
        self.goal: tuple[int, int] | None = None
        self.phase_before_fear: str = "Scatter"
        self.fear_start: int = 0
        self.fear_until: int = 0

    @abstractmethod
    def select_goal(self, data: Any) -> None:
        """Selects the main objective to follow"""
        pass

    def change_phase(self, data: str) -> None:
        """Changes the ghost phase"""
        if data not in ["Chase", "Scatter", "Fearful"]:
            return

        self.phase = data

    def frighten(self, current_time: int) -> None:
        """Enter fearful mode for 5s if not already."""
        if self.phase != "Fearful":
            self.phase_before_fear = self.phase
            self.fear_start = current_time
        self.fear_until = current_time + 5000
        self.change_phase("Fearful")

    def update_phase(self, current_time: int, scatter_goal: tuple[int, int]
                     ) -> None:
        """Update the ghost phase based on time and position."""
        if self.phase == "Fearful":
            if current_time < self.fear_until:
                return
            self.change_phase(self.phase_before_fear)
            self.phase_started += self.fear_until - self.fear_start

        elapsed = current_time - self.phase_started

        if self.phase == "Scatter":
            if elapsed >= 7000 or self.get_position() == scatter_goal:
                self.change_phase("Chase")
                self.phase_started = current_time
        elif self.phase == "Chase":
            if elapsed >= 20000:
                self.change_phase("Scatter")
                self.phase_started = current_time

    def fearful_movement(self, maze: Maze) -> bool:
        """Select and execute a random valid movement."""
        current = self.get_position()

        dx, dy = self.direction.value
        opposite = Direction((-dx, -dy))

        available: list[Direction] = []

        for direction, wall in DIRECTION_WALL.items():
            if direction is Direction.NONE:
                continue

            dx, dy = direction.value
            destination = (current[0] + dx, current[1] + dy)

            if maze.can_move(current, destination, wall):
                available.append(direction)

        if not available:
            return False

        if len(available) > 1 and opposite in available:
            available.remove(opposite)

        self.set_direction(choice(available))

        return self.move(maze)

    def select_movement(self, maze: Maze) -> bool:
        """Find the shortest path and select the first movement."""

        if self.phase == "Fearful":
            return self.fearful_movement(maze)

        start = self.get_position()
        goal = self.goal

        if goal is None or start == goal:
            return False

        direction: Direction = self.direction
        dx, dy = direction.value
        opposite = Direction((-dx, -dy))

        visited: set[tuple[int, int]] = {start}
        queue: deque[tuple[int, int]] = deque([start])
        parents: dict[tuple[int, int], tuple[int, int]] = {}
        available_directions: list[Direction] = []

        while queue:
            current = queue.popleft()

            if current == goal:
                break

            for candidate_direction, wall in DIRECTION_WALL.items():
                if candidate_direction is Direction.NONE:
                    continue

                dx, dy = direction.value
                destination = (start[0] + dx, start[1] + dy)

                if maze.can_move(start, destination, wall):
                    available_directions.append(direction)

                if (
                    current == start and candidate_direction is opposite and
                    len(available_directions) > 1
                ):
                    continue

                dx, dy = candidate_direction.value
                dest = (current[0] + dx, current[1] + dy)

                if dest in visited:
                    continue

                if maze.can_move(current, dest, wall):
                    visited.add(dest)
                    parents[dest] = current
                    queue.append(dest)

        if goal not in parents:
            return False

        next_position = goal

        while parents[next_position] != start:
            next_position = parents[next_position]

        dx = next_position[0] - start[0]
        dy = next_position[1] - start[1]
        self.set_direction(Direction((dx, dy)))

        return self.move(maze)


class Blinky(Ghost):
    """Represent a Red Ghost. Follows agressively the player."""

    def __init__(self, x: int, y: int) -> None:
        super().__init__(x, y)
        self.direction = Direction.WEST

    def select_goal(self, data: dict[str, tuple[int, int]]) -> None:
        if self.phase == "Chase":
            self.goal = data["Chase"]
        elif self.phase == "Scatter":
            self.goal = data["Scatter"]
