*This project has been created as part of the 42 curriculum by scamlett, lupalomi.*

# Pac-Man

## Description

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
- Escape: close the game.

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

## Implementation

## General Software Architecture

## Project Management

## Resources

- [42 Pac-Man subject](docs/en.subject.pdf).
- [pygame documentation](https://www.pygame.org/docs/).

### AI Usage
