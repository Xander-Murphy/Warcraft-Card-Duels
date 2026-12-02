---
marp: true
size: 16:9
paginate: true
style: |
  section { font-size: 26px; }
  section.screenshot { font-size: 23px; }
  table { font-size: 22px; }
---

# Warcraft Card Duels
## User Manual

A turn-based RPG: build a team of three heroes, fight through waves of enemies, and defeat the boss of each dungeon.

---

## Two Ways to Play

**In your browser (no install)**
https://xander-murphy.github.io/Warcraft-Card-Duels/ → **Play in your browser**
The first load takes a few seconds; click the game once it appears.

**On your computer**
- Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/)

```bash
git clone https://github.com/Xander-Murphy/Warcraft-Card-Duels.git
cd Warcraft-Card-Duels
uv run src/main.py
```

uv installs pygame automatically the first time.

---

## Controls

| Action | Keyboard | Mouse |
| --- | --- | --- |
| Move the highlight | Arrow keys or W A S D | Hover |
| Select / choose | Space | Left-click |
| Confirm / end the round | Enter | Click the button (Confirm, End Round…) |
| Go back | Esc | Back button (top left) or right-click in combat |

Mouse and keyboard can be mixed at any time.

---

## Starting a Run

1. **Main Menu:** choose **Start Game**
2. **Select Your Team:** pick 3 heroes, then **Confirm**
   - The panel on the right shows the highlighted hero's stats and abilities
3. **Choose a Dungeon:** pick one, then **Enter Dungeon**
4. **Dungeon:** see your party's health and what's next, then **Begin Encounter**
5. **Encounter:** see the enemies, then **Begin Combat**

---

<!-- _class: screenshot -->

![bg right:50% fit](images/final-team.png)

## The Heroes

| Hero | Class |
| --- | --- |
| Koryne | Arcane Mage |
| Genjo | Subtlety Rogue |
| Scatter | Survival Hunter |
| Braeks | Fury Warrior |
| Liora | Holy Priest |
| Torvald | Protection Paladin |
| Vesk | Affliction Warlock |
| Tamaru | Elemental Shaman |

Each has 3 to 4 abilities plus a **Basic Attack** that is always available.

---

<!-- _class: screenshot -->

![bg right:52% fit](images/final-combat.png)

## A Round of Combat

1. Each enemy's plan is shown in red under its name
2. Pick a hero, then an ability
3. Single-target abilities ask for a target: an enemy, or an ally for heals
4. When every living hero has an action, press **Enter** or click **End Round**
5. Everyone acts in order of **speed** (some abilities have priority and go first)
6. Status effects tick at the end of the round

Changed your mind? Pick the hero again before ending the round.

---

## Reading the Combat Screen

- **HP** shows current / max health; defeated characters are grey
- **Status effects** appear above a name with rounds left, e.g. `Poison (2)`
  - Red: harmful (damage over time, debuffs)
  - Green: helpful (buffs, immunities)
- **Abilities** on cooldown show `(CD 2)`: rounds until usable again
- The **log** in the middle shows what happened last round

---

## Ability Effects

| Effect | What it does |
| --- | --- |
| Damage | Power scaled by the user's attack, reduced by resistances and defense |
| Healing | Restores health to a living ally, scaled by attack |
| Damage over time | Burns, bleeds, poisons and curses that hit every round |
| Buffs / debuffs | Raise or lower attack, defense, speed or resistances |
| Immunity | Blocks a school of damage, e.g. Evasion blocks physical |

Re-applying an effect refreshes its duration rather than stacking it.

---

<!-- _class: screenshot -->

![bg right:50% fit](images/final-boss.png)

## Dungeons

| Dungeon | Difficulty | Boss |
| --- | --- | --- |
| Ragefire Chasm | Easy | Taragaman the Hungerer |
| Wailing Caverns | Medium | Mutanus the Devourer |
| The Deadmines | Hard | Edwin VanCleef |

Each run is **3 waves** of 2 to 3 enemies, then the **boss** alone. Later waves are stronger.

---

## Between Fights

- **Damage carries over** from one fight to the next, as do cooldowns
- After each win, surviving heroes **recover 30%** of their max health
- Defeated heroes stay down, **except right before the boss**: they get back up with 15% health and **Second Wind** (+30% resistance for their first round)

## Winning and Losing

- Defeat the boss → **Dungeon Cleared** → choose another dungeon
- Lose every hero → **Game Over** → back to the main menu

---

## Tips

- Watch enemy intents and protect the hero they're targeting
- Enemies have personalities: some hit your weakest hero, some your lowest defense, some pick one hero and never stop
- A healer (Liora or Tamaru) makes long boss fights much easier
- Save big cooldowns for the boss when you can
- Damage over time keeps working while your heroes do other things

---

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `uv: command not found` | Install uv: https://docs.astral.sh/uv/ |
| Wrong Python version | uv downloads Python 3.13 if needed; or install it yourself |
| Browser game shows a blank screen | Wait for it to load, then click inside it |
| Browser game stopped after Quit Game | Reload the page |

Source code and issues: https://github.com/Xander-Murphy/Warcraft-Card-Duels
