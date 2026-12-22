# Project management

## Team and ownership

| Member | Login | Role
|---|---|---|
| A | `scamlett` | Visuals, config file, maze, documentation |
| B | `lupalomi` | Simulation, game logic, level flow, ghosts, testing |

Both members review each other's pull requests and can explain the other's code.

## Kanban board

Format: `[owner] [phase] description (started YYYY-MM-DD)`.

### Backlog

- [ ] [A] P2 Ghost sprite art and edible flashing
- [ ] [A] P2 Victory screen and name entry after game end
- [ ] [A] P5 PyInstaller spec and Linux build
- [ ] [A] P5 itch.io unlisted build
- [ ] [B] P2 Level timer and timeout rule
- [ ] [B] P2 Pacgums, super-pacgums, score, lives, respawn
- [ ] [B] P3 Four ghosts with distinct chase behavior
- [ ] [B] P3 Edible mode, flee, eat, respawn
- [ ] [B] P4 pytest suite for config, scores, maze, scoring
- [ ] [B] P4 Cheat mode (5 toggles, visible indicator)
- [ ] [B] P5 Acceptance test log and demo script
- [ ] [B] P1 Maze adapter around the assigned package
- [ ] [Both] P5 Clean clone install test
- [ ] [Both] P6 Recode practice and cross walkthrough

### Ready

Cards with no blockers left. Pick from the top.

- [ ] [A] P2 Add name entry after game over and save the resulting score
- [ ] [A] P2 Instructions screen and keyboard navigation
- [ ] [A] P3 Improve menu navigation and add a dedicated highscores scene
- [ ] [A] P5 Prepare the Linux packaging and itch.io build
- [ ] [Both] P5 Clean clone install test

### In progress


### Done

Move finished cards here with the finish date. Do not delete them.

- [x] [A] P0 Repository skeleton and documentation (2026-11-14)
- [x] [A] P1 Config loader with comments, defaults, and invalid-value warnings (2026-12-15)
- [x] [A] P1 Pygame window shell and menu scene (2026-12-09)
- [x] [A] P2 Highscore storage, sorting, validation, and menu display (2026-12-18)
- [x] [A] P2 HUD with level, time, lives, and score (2026-12-13)
- [x] [A] P2 Pause menu with resume and return to menu (2026-12-18)
- [x] [A] P2 Game-over screen and return-to-menu flow (2026-12-18)
- [x] [A] P2 Directional Pac-Man and ghost sprite rendering (2026-12-09)
- [x] [A] P2 Config and menu test coverage (2026-12-18)
- [x] [A] P1 15 by 15 maze adapter and wall bitmask representation (2026-12-15)
- [x] [A] P2 Game state enum, pause, resume, life, and game-over helpers (2026-12-18)
- [x] [B] P1 Player grid movement and wall collision (2026-12-17)

## Implemented status

### Student A

- Config loading and validation
- Pygame application window and 60 FPS game loop
- Main menu and top-10 highscore screen
- Maze adapter and maze drawing setup
- Pac-Man and ghost sprite assets/rendering
- HUD, pause overlay, game-over overlay, and menu return flow
- Highscore JSON loading, validation, sorting, and saving
- Game state enum and menu, pause, resume, life, and game-over helpers
- Documentation and config/menu tests.

### Student B

- Player entity movement and wall-collision rules
- Maze wall-collision checks and opposite-wall handling
- Smooth movement and requested-direction buffering
- Player and ghost entity classes
