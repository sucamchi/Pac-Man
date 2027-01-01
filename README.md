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
Missing or invalid values produce a warning on stderr and are replaced with safe defaults.

| Key | Type | Default | Meaning |
|---|---|---|---|
| `lives` | integer | `3` | Starting lives, minimum 1 |
| `points_per_pacgum` | integer | `10` | Points for a small dot, minimum 0 |
| `points_per_super_pacgum` | integer | `50` | Points for a power pellet, minimum 0 |
| `points_per_ghost` | integer | `200` | Points for an edible ghost, minimum 0 |
| `time` | integer | `90` | Level time limit in seconds, minimum 1 |
| `seed` | integer | `42` | Seed for the first level, minimum 1 |

Example: see `config.json`.

## Controls

- Up/Down (menu): move selection
- Space/Enter (menu): select option
- Space: pause/resume game.
- Arrow keys: move Pac-man around the maze.
- ESC: Return to the main menu.


## Highscores

The highscores screen displays the top 10 entries from `highscores.json` in the
current working directory.
The file is a JSON list with two fields per entry: `name` and `score`.

```json
[
  {"name": "PLAYER 1", "score": 1110},
  {"name": "PLAYER 2", "score": 20}
]
```

## Maze Generation

The maze adapter uses the bundled
[MazeGenerator](mazegenerator/mazegenerator.py) with a fixed size of 15 by 15.
It generates an imperfect maze with loops and attempts
to remove dead ends. When the maze is large enough, it includes a blocked `42`
pattern in the center.

Each cell stores its walls as a bitmask: north `1`, east `2`, south `4`, and
west `8`. A cell with value `15` is treated as solid. The generator also finds
the shortest path between its entry and exit.

The game has a fixed count of 10 levels. The first level uses a set seed
and later levels use random seeds.

Eating a super-pacgum makes ghosts turn blue and "frightened" and move
randomly. Frightened mode lasts 5 seconds, and ghosts flash during the final moments.
Eating another super-pacgum restarts the timer.

## Implementation

We decided to use Pygame for the visuals and input handling instead of MLX for multiple reasons:
- Easier handling of graphics and input.
- More community support, resources and documentation.
- Simpler and cleaner code structure.

We were careful to make sure the code adhered to the subject and only used functions that had an equivalent in MLX. Therefore, there is no sound support.

## General Software Architecture

`pac-man.py` loads the configuration and starts the application. `src/game.py`
holds game state and creates the current maze; `src/visuals.py` handles the visuals,
rendering, and Pygame window lifecycle. `src/entities.py` holds entity and
movement data. `src/maze.py` adapts the mazegenerator package. `src/config.py` validates configuration, and `src/highscore.py` loads and saves scores.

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
- [The Pac-man Dossier](https://pacman.holenet.info/).

### AI Usage

AI was used in a responsible manner for testing, edge cases, and documentation.