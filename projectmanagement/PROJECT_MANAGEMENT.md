# Project management

## Team and ownership

| Member | Login | Role
|---|---|---|
| A | `scamlett` | Visuals, config file, maze, documentation |
| B | `lupalomi` | Simulation, game logic, level flow, ghosts, testing |

Both members review each other's pull requests and can explain the other's code.

## Kanban board

We decided a Kanban board would help track tasks. We modified it as we went along to reflect progress.

Format: `[owner] [phase] description`. Completed cards use DD-MM-YYYY.

### Backlog

- [ ] [B] P4 pytest suite for config, scores, maze, scoring
- [ ] [B] P4 Cheat mode
- [ ] [A] P5 Prepare the Linux packaging and itch.io build
- [ ] [Both] P5 Clean clone install test
- [ ] [Both] P6 Recode practice and cross walkthrough

### In progress

- [ ] [B] P3 Four ghosts with distinct chase behavior
- [ ] [B] P3 Ghost collision
- [ ] [B] P3 Frightened ghost edible mode scoring and respawn
- [ ] [B] P3 Pac-man lives loss and respawn

### Done

Move finished cards here with the finish date. Do not delete them.

- [x] [A] P0 Repository skeleton and documentation (14-11-2026)
- [x] [A] P2 Directional Pac-Man and ghost sprite rendering (09-12-2026)
- [x] [A] P1 Pygame window shell and menu scene (09-12-2026)
- [x] [A] P1 15x15 maze adapter and wall bitmask representation (15-12-2026)
- [x] [A] P1 Config loader with comments, defaults, and invalid-value warnings (15-12-2026)
- [x] [B] P1 Player grid movement and wall collision (17-12-2026)
- [x] [A] P2 HUD with level, time, lives, and score (18-12-2026)
- [x] [A] P2 Highscore storage, sorting, validation, and menu display (18-12-2026)
- [x] [A] P2 Pause menu with resume and return to menu (18-12-2026)
- [x] [A] P2 Level timer and timeout rule (18-12-2026)
- [x] [A] P2 Game-over screen and return-to-menu flow (18-12-2026)
- [x] [A] P2 Config and menu test coverage (18-12-2026)
- [x] [A] P2 Game state enum, pause, resume, life, and game-over helpers (18-12-2026)
- [x] [A] P1 Import new UI font (27-12-2026)
- [x] [B] P2 Pacgums, super-pacgums and scoring (31-12-2026)
- [x] [B] P2 Ghost AI and frightened movement (31-12-2026)
- [x] [A] P2 Level progression, victory screen and name entry (01-01-2027)
- [x] [A] P1 Frightened mode (01-01-2027)
- [x] [A] P2 Instructions screen (01-01-2027)
- [x] [A] P2 Selectable main menu (01-01-2027)
