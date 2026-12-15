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
- [ ] [A] P2 Pause menu (resume, main menu)
- [ ] [A] P2 Game over and victory screens with name entry
- [ ] [A] P4 Faulty config test matrix
- [ ] [A] P5 PyInstaller spec and Linux build
- [ ] [A] P5 itch.io unlisted build and link
- [ ] [B] P2 Level timer and timeout rule
- [ ] [B] P3 Four ghosts with distinct chase behavior
- [ ] [B] P3 Edible mode, flee, eat, respawn
- [ ] [B] P4 Cheat mode (5 toggles, visible indicator)
- [ ] [B] P5 Acceptance test log and demo script
- [ ] [Both] P5 Clean clone install test
- [ ] [Both] P6 Recode practice and cross walkthrough

### Ready

Cards with no blockers left. Pick from the top.

- [ ] [A] P1 Config loader with comments and defaults
- [ ] [A] P1 pygame window shell, scene state, dirty flag
- [ ] [B] P1 Maze adapter around the assigned package
- [ ] [B] P1 Player grid movement and wall collision
- [ ] [B] P2 Pacgums, super-pacgums, score, lives, respawn
- [ ] [A] P2 Highscore storage and menu screen
- [ ] [A] P2 HUD (score, lives, level, time)
- [ ] [B] P4 pytest suite for config, scores, maze, scoring

### In progress

- [ ] [Both] P0 Install pygame, verify window (started YYYY-MM-DD)
- [ ] [Both] P0 Read the assigned maze package, agree interfaces
      (started YYYY-MM-DD)

### Review

A card enters Review only when it passes lint and the manual check.

- [ ] (empty)

### Done

Move finished cards here with the finish date. Do not delete them.

- [x] P0 Repository skeleton and docs (YYYY-MM-DD)
