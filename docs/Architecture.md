---
marp: true
size: 16:9
paginate: true
style: |
  section { font-size: 25px; }
  pre { font-size: 18px; line-height: 1.3; }
  table { font-size: 21px; }
---

# Warcraft Card Duels
## Architecture & Design

Python 3.13 · pygame · uv

---

## Layers

```text
  main.py ──► Game ─────────────► Screens (one per GameState)      pygame lives here
                │                     │
                │                     ▼
                │              CombatController (selection states)  no pygame
                ▼                     │
   Run state: party, dungeon,         ▼
   encounter, recovery          Combat ──► CombatRound ──► ActionQueue ──► Action
                                  │                                         │
                                  ▼                                         ▼
                           Character / Hero / Enemy ◄── Ability ──► AbilityEffect
                                  │                                         │
                                  ▼                                         ▼
                            StatusEffect                            TargetResolver
```

Rules never import pygame, so they are tested without a window.

---

## Source Layout

| Area | Files |
| --- | --- |
| Game flow | `main.py`, `game.py`, `states.py` |
| Characters | `characters.py`, `heroes.py`, `enemies.py`, `enemy_behavior.py` |
| Abilities | `abilities.py`, `ability_effects.py`, `effects.py`, `targeting.py` |
| Combat | `combat.py`, `combat_round.py`, `action_queue.py`, `actions.py`, `combat_controller.py` |
| Runs | `encounters.py`, `lib/balance.py` |
| Data | `hero_data.py`, `enemy_data.py`, `effects_data.py`, `ability_data/` |
| Screens | `screens/` (one per state, plus `base.py`, `widgets.py`, `hero_details.py`) |
| Shared | `lib/types.py`, `lib/colors.py`, `lib/prototype.py` |

---

## Game States (State pattern)

```text
MAIN_MENU ─► TEAM_SELECTION ─► DUNGEON_SELECTION ─► DUNGEON ─► ENCOUNTER ─► COMBAT
    ▲                                 ▲               ▲                      │
    │                                 │               └── win, more fights ──┤
    │                                 └──── GAME_WON ◄── win, boss beaten ───┤
    └─────────────────────────────── GAME_OVER ◄──────── party defeated ─────┘
```

- `Game` keeps a `GameState → Screen` map and calls `handle_input`, `handle_click` and `draw` on the current one
- `Game.finish_combat` decides what comes after a fight, so screens don't

---

## Characters and Abilities

```text
Prototype (clone)
├── Character ── health, stats, resistances, active effects, cooldowns
│   ├── Hero
│   └── Enemy ── behavior: EnemyBehavior, actions_per_round, class "Physical" / "Caster" / "Boss"
├── Ability ── power, cooldown, target type, school, priority, effects: [AbilityEffect]
└── StatusEffect ── buff / debuff / damage over time / immunity, duration

AbilityEffect (ABC)           TargetResolver (ABC)          EnemyBehavior (ABC)
├── DamageEffect              ├── SingleEnemyResolver       ├── RandomBehavior
├── HealEffect                ├── AllEnemiesResolver        └── RuleBehavior (75% rule)
├── ApplyStatusEffect         ├── SingleAllyResolver            ├── AggressiveBehavior
└── DispelEffect              ├── AllAlliesResolver             ├── FocusedBehavior
                              └── SelfResolver                  └── BullyBehavior
```

---

## A Round of Combat

1. `Combat.plan_enemy_actions()` asks each enemy's behavior for an action, shown as intents
2. The player queues one `Action` per living hero through `CombatController`
3. `Combat.resolve_round()`:
   - sorts the `ActionQueue` by speed plus ability priority (heroes win ties)
   - runs each `Action`, which skips dead actors and fizzles if all targets are dead
   - each `Ability` applies its effects to each target; damage goes immunity → resistance → defense
   - ends the round: effects tick, cooldowns count down
4. `Combat` reports victory or defeat, and the screen hands the result to `Game.finish_combat`

---

## Input: Keyboard and Mouse

- **Keyboard:** each screen maps keys to small action methods such as `_confirm` and `_back`
- **Mouse:** while drawing, a screen registers `ClickRegion`s that call the same methods
  - `Screen.handle_click` and `handle_hover` find the region under the mouse
  - Hover moves the same cursor the arrow keys move
- **Combat:** `CombatController` has keyboard verbs (move, confirm, cancel) and mouse verbs (`click_character`, `click_ability`), backed by `SelectionState` classes: `HeroSelection`, `AbilitySelection`, `TargetSelection`, `FightOver`
- Clicks are ignored until a newly opened screen has drawn once

---

## Design Principles

- **Abstraction:** `AbilityEffect`, `TargetResolver`, `EnemyBehavior`, `SelectionState` and `Screen` define what, not how
- **Polymorphism:** `Combat` calls `effect.apply()`, `behavior.choose_action()`, `screen.draw()` without knowing the subclass
- **Inheritance:** `Hero` and `Enemy` share `Character`; screens share `Screen`
- **Encapsulation:** characters own their health, effects and cooldowns; `Combat` owns turn order
- **Composition:** an `Ability` is a list of effects; an `Enemy` holds a behavior; `Game` holds screens
- **SOLID:** one job per class; new effects, behaviors, targets and screens are new subclasses (Open/Closed); `Combat` depends on abstractions, not concrete behaviors (Dependency Inversion)

---

## Design Patterns

| Pattern | Where | Why |
| --- | --- | --- |
| Prototype | Characters, abilities, status effects | Data files hold prototypes; every fight uses clones, so fights never share state |
| Strategy | Ability effects, targeting, enemy behaviors | Swap behavior without changing `Combat` |
| State | `GameState` screens, combat `SelectionState`s | Each step handles its own input |
| Template Method | `RuleBehavior`, `EndScreen` | Subclasses fill in one step |
| Composite-style data | `Ability` with many effects | Abilities combine damage, heals and statuses |

---

## Testing

| Type | Count | What |
| --- | --- | --- |
| Unit | 269 | One class or function |
| Integration | 96 | Real pieces together: screens, full fights, runs |
| Acceptance | 7 | A player's view: whole dungeon runs, mouse-only play |

- Run from `src/`: `uv run --with pytest python -m pytest ../tests`
- Balance is guarded by tests that simulate full runs
- The website build runs the tests first; a failing test stops the deploy

---

## Build and Deployment

- **Desktop:** `uv run src/main.py`
- **Browser:** `Game.run` is async, so the same loop runs in the browser through pygbag (pygame for WebAssembly)
- **GitHub Pages:** `.github/workflows/pages.yml` runs on every push to `main`:
  1. run the tests
  2. build the browser version with pygbag
  3. publish `site/` plus the game at `/play/`
- Website: https://xander-murphy.github.io/Warcraft-Card-Duels/
