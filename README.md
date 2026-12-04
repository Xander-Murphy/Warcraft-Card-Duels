# Warcraft-Card-Duels
This is my individual project for ASE 420, ASE 330 and serves as a baseline for my Capstone project.

**Play it in your browser:** https://xander-murphy.github.io/Warcraft-Card-Duels/

## Links

| | |
| --- | --- |
| Website (GitHub Pages) | https://xander-murphy.github.io/Warcraft-Card-Duels/ |
| Play in the browser | https://xander-murphy.github.io/Warcraft-Card-Duels/play/ |
| Canvas project page (ASE 420) | https://nku.instructure.com/courses/91834/pages/individual-project-page-of-xander-murphy |
| Canvas progress page (ASE 420) | https://nku.instructure.com/courses/91834/pages/individual-project-progress-page-of-xander-murphy-in-ase420 |
| Source code | [`src/`](src/) |
| Tests | [`tests/`](tests/): [unit](tests/unit/), [integration](tests/integration/), [acceptance](tests/acceptance/) |
| User Manual | [Markdown](docs/UserManual.md) · [PDF](docs/UserManual.pdf) |
| Architecture & Design | [Markdown](docs/Architecture.md) · [PDF](docs/Architecture.pdf) |
| Project plan (PPP) | [Markdown](docs/presentations/PPP.md) · [PDF](docs/presentations/PPP.pdf) |
| Business case | [Markdown](docs/Business.md) · [Presentation PDF](docs/presentations/BusinessPresentation.pdf) |
| Presentations | [Sprint 1](docs/presentations/S1P.pdf) · [Final](docs/presentations/FinalPresentation.pdf) |
| Weekly reports | [`docs/weekly-reports/`](docs/weekly-reports/) |
| Website source | [`site/`](site/) · [deploy workflow](.github/workflows/pages.yml) |

## Project Description

A Python-based turn-based RPG where players build a team of three heroes with unique abilities and fight groups of enemies before facing powerful bosses.

## Problem

Players want an engaging turn-based RPG experience with varied heroes, abilities, enemies, and challenging encounters.

## Solution

Players can:

* Build a team of 3 heroes
* Choose from a variety of heroes with different abilities
* Fight randomly generated groups of 2–3 enemies
* Progress through increasingly difficult encounters
* Face powerful boss enemies

## Technology

* **Python** — Primary programming language
* **Pygame** — Game interface, graphics, and user input
* **uv** — Python project and dependency management

## Setup

### Requirements

* Python 3.13 or newer
* [uv](https://docs.astral.sh/uv/) (installs pygame for you)

### Installation

Clone the repository and move into it:

```bash
git clone https://github.com/Xander-Murphy/Warcraft-Card-Duels
cd Warcraft-Card-Duels
```

### Running the Game

```bash
uv run src/main.py
```

The first run installs pygame into a local virtual environment automatically.

### Running the Tests

From the `src` folder:

```bash
cd src
uv run --with pytest python -m pytest ../tests
```

## Current Plan

The project is divided into two 5-week sprints.

### Sprint 1 — Foundation & Core Combat

**Goal:** Build the foundation of the game and establish a modular combat architecture.

| Week | Milestone                  |
| ---- | -------------------------- |
| 4    | Project setup              |
| 5    | Game states                |
| 6    | Characters                 |
| 7    | Turns and actions          |
| 8    | Win conditions and testing |

**Sprint 1 Features:**

- Hero/team system
- Core combat system

**Sprint 1 Deliverable:** A playable combat environment demonstrating heroes, enemies, turn-based combat, displayed statistics, and victory/defeat conditions.

### Sprint 2 — Heroes, Abilities & Progression

**Goal:** Turn the combat prototype into the intended gameplay experience.

| Week | Milestone                            |
| ---- | ------------------------------------ |
| 10   | New heroes                           |
| 11   | Team selection                       |
| 12   | Hero abilities                       |
| 13   | Enemy types and encounters           |
| 14   | Bosses, balancing, and final testing |

**Sprint 2 Features:**

- Completed combat system
- Encounters and Progression

**Sprint 2 Deliverable:** A complete playable experience where players select a team, use unique abilities, fight varied enemy encounters, progress through the game, and face stronger bosses.
