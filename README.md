*This project has been created as part of the 42 curriculum by scamlett, lupalomi.*

# Pac-Man

## Description
A Python implementation of the classic Pac-Man game using Pygame.

## Instructions

### Requirements
- Python 3.10 or higher
- uv (Python package manager)

### Installation

```bash
make install
```

This runs `uv sync`, which installs `pygame` and other dependencies.

### Running

```bash
make run
```

The program takes exactly one argument, a JSON config file (see the Configuration section).


## Configuration

The config is a JSON file. Unknown keys are ignored.
Missing or invalid values are replaced with the defaults below.

| Key | Type | Default | Meaning |
|---|---|---|---|
| `highscore_filename` | string | `highscores.json` | File used to persist scores |
| `lives` | integer | `3` | Starting lives, minimum 1 |
| `points_per_pacgum` | integer | `10` | Points for a small dot, minimum 0 |
| `points_per_super_pacgum` | integer | `50` | Points for a power pellet, minimum 0 |
| `points_per_ghost` | integer | `200` | Points for an edible ghost, minimum 0 |
| `level_max_time` | integer | `90` | Level time limit in seconds, minimum 1 |
| `seed` | integer | `42` | Seed for the first level, minimum 0 |

Example: see `config.json`.

## Controls

- Space: start the game/pause/unpause
- Arrow keys: change Pac-Man's facing direction.
- Close the window to exit.

## Highscore

The main menu displays the top 10 entries from the configured highscore file.
The file is a JSON list, for example:

```json
[
  {"name": "PLAYER 1", "score": 1110},
  {"name": "PLAYER 2", "score": 20}
]
```

## Maze Generation

The maze adapter uses the bundled
[MazeGenerator](mazegenerator/mazegenerator.py) with each level's configured
width, height, and seed. It generates an imperfect maze with loops and attempts
to remove dead ends. When the maze is large enough, it includes a blocked `42`
pattern in the center.

Each cell stores its walls as a bitmask: north `1`, east `2`, south `4`, and
west `8`. A cell with value `15` is treated as solid. The generator also finds
the shortest path between its entry and exit.

The default first-level seed is `42`; a positive seed gives a repeatable maze,
while `0` selects a random seed. Later levels default to `0`, though individual
levels can specify their own seed. The current game only displays the first
level.

## Implementation

## General Software Architecture

`pac-man.py` loads the configuration and starts the application. `src/game.py`
holds game state and creates the current maze; `src/visuals.py` handles the visuals,
rendering, and Pygame window lifecycle. `src/highscore.py` loads saved scores.

## Project Management

The project is split between **scamlett**, responsible for presentation,
data, configuration, highscores, documentation, and packaging, and
**lupalomi**, who is responsible for simulation (game logic, movement, ghosts, level
flow...) Both members review each other's work.

The [project plan](docs/plan.md) outlines the development phases, and the
[project management board](projectmanagement/PROJECT_MANAGEMENT.md) contains
the task backlog and planned schedule. The team workflow uses feature or fix
branches and peer-reviewed pull requests, as described in the
[Git guidelines](projectmanagement/GIT_GUIDELINES.md).

## Resources

- [42 Pac-Man subject](docs/en.subject.pdf).
- [pygame documentation](https://www.pygame.org/docs/).

### AI Usage

AI was used in a responsible manner for testing, edge cases, and documentation.