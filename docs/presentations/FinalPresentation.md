---
marp: true
size: 16:9
paginate: true
style: |
  section.screenshot { font-size: 24px; }
  section.screenshot h2 { font-size: 34px; }
---

# Warcraft Card Duels
## Final Presentation
### By: Xander Murphy

ASE 420

---

## Project Description

- **Problem:** Players want an engaging turn-based RPG with varied heroes, abilities, enemies and challenging boss fights
- **Goal:** A turn-based RPG with a variety of heroes with unique abilities and enemies to face
- **Solution:** A Python and pygame game where players build a team of 3 heroes and fight through randomly generated enemy groups before facing a boss

---

## Core Features

| Feature | Status |
| --- | --- |
| Heroes & Team System | Complete |
| Combat System | Complete |
| Encounters & Progression | Complete |

**3 / 3 features and 13 / 13 requirements complete**

---

<!-- _class: screenshot -->

![bg right:52% fit](../images/final-team.png)

## Feature 1: Heroes & Team

- 8 heroes, each with a unique class, specialization and stats
- 3 to 4 unique abilities per hero, with no two abilities alike
- Pick a team of 3 to take into a dungeon
- A details panel shows the highlighted hero's stats, resistances and abilities

---

<!-- _class: screenshot -->

![bg right:52% fit](../images/final-combat.png)

## Feature 2: Combat

- Turn order from speed plus ability priority
- Damage, healing, damage over time, buffs, debuffs, immunities and cleansing
- Status effects show above each character with rounds left
- Enemies show what they plan to do before you choose
- Victory and defeat detected every round

---

<!-- _class: screenshot -->

![bg right:52% fit](../images/final-boss.png)

## Feature 3: Encounters & Progression

- 3 dungeons: Easy, Medium and Hard
- 3 waves of 2 to 3 random enemies, then a boss
- Enemies get stronger in later encounters
- 4 enemy behaviors: Random, Aggressive, Focused and Bully
- Heroes recover between fights and get back up before the boss

---

## Requirements: 13 / 13

| Heroes & Team | Combat | Encounters & Progression |
| --- | --- | --- |
| Substantial roster (8 heroes) | Turn order | Waves of 2 to 3 random enemies |
| Unique class, spec and stats | Every hero and enemy uses abilities | Enemy types and behaviors |
| 3 to 5 unique abilities | Unique effects | Scaling difficulty |
| Team of 3 | Health and stats tracked | Clear victory conditions |
| | Victory and defeat | |

---

## Architecture

- **Rules:** `Combat`, `Character`, `Ability` and effects know nothing about pygame
- **Controller:** `CombatController` turns key presses and clicks into game actions
- **Screens:** one thin pygame screen per game state that only draws and passes input on
- **Data:** heroes, enemies, abilities and status effects live in their own data files, so content is added without touching the rules

---

## Design Principles

- **APIEC:** abstract base classes, polymorphic effects and behaviors, a shared `Character` base, encapsulated state, and abilities composed of effects
- **SOLID:** each class has one job; new effects, behaviors and screens are new subclasses rather than edits
- **Patterns:**
  - Prototype: heroes and enemies are cloned, so fights never share state
  - Strategy: ability effects, targeting rules and enemy behaviors
  - State: game screens and combat selection steps
  - Template Method: enemy behaviors and end screens

---

## Testing

| Type | Tests |
| --- | --- |
| Unit | 269 |
| Integration | 95 |
| Acceptance | 7 |
| **Total** | **371** |

- 10 regression tests guard bugs that actually happened
- Every new feature was checked by deliberately breaking it and confirming a test failed
- Acceptance tests play whole dungeon runs, including with the mouse only

---

## Balancing with Simulation

Simulated 10,080 full runs across all 56 possible teams

| Dungeon | Before balancing | After |
| --- | --- | --- |
| Ragefire Chasm (Easy) | 31% | 93% |
| Wailing Caverns (Medium) | 33% | 73% |
| The Deadmines (Hard) | 6% | 58% |

Changes: recovery between fights, a revive before the boss, single-action bosses, and hero and boss tuning

---

## Sprint 2 Progress

- **Week 9:** Status effects shown in combat, party status between fights, hero details
- **Week 10:** Aggressive, Focused and Bully enemy behaviors
- **Week 11:** Four new heroes and a 4th ability for the originals
- **Week 12:** Two abilities for every enemy; Physical vs Caster enemies
- **Week 13:** Bosses, dungeon tiers and enemy scaling
- **Week 14:** Balancing and full mouse support

---

## Final Metrics

- Source code: 3,937 lines across 39 files
- Test code: 5,241 lines
- Tests: 371 (269 unit, 95 integration, 7 acceptance)
- Features completed: 3 / 3 (100%)
- Requirements completed: 13 / 13 (100%)

---

## Sprint 2 Retrospective

**What went well**
- Each feature landed in small, separately tested steps
- Simulation made balance decisions data-driven

**What went wrong**
- First boss design was far too strong and had to be reworked
- The original vision of 1 to 3 enemies per wave proved too easy and changed to 2 to 3

**What I learned**
- Good design principles make new content cheap to add
- Tests can catch design mistakes, not just bugs

---

# Thank You

## Questions?

![bg right:50% fit](../images/final-cleared.png)
