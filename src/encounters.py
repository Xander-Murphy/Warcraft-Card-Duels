import random

from enemy_behavior import roll_behavior
from enemy_data import *

RAGEFIRE_ENCOUNTERS = {
  1: [RAGEFIRE_TROG, RAGEFIRE_SHAMAN],
  2: [EARTHBORER, MOLTEN_ELEMENTAL],
  3: [SEARING_BLADE_CULTIST, SEARING_BLADE_ENFORCER, SEARING_BLADE_WARLOCK]
}

WAILING_CAVERNS_ENCOUNTERS = {
  1: [DEVIATE_GUARDIAN, DEVIATE_RAVAGER ,DEVIATE_RAVAGER],
  2: [DEVIATE_SHAMBLER, DEVIATE_VIPER, DEVIATE_LASHER],
  3: [DRUID_OF_THE_FANG, DEVIATE_SHAMBLER, DRUID_OF_THE_FANG]
}

DEADMINES_ENCOUNTERS = {
  1: [DEFIAS_MINER, DEFIAS_STRIP_MINER],
  2: [GOBLIN_CRAFTSMAN, GOBLIN_ENGINEER, GOBLIN_WOODCARVER],
  3: [DEFIAS_BLACKGUARD, DEFIAS_EVOKER, DEFIAS_WIZARD, DEFIAS_PIRATE, DEFIAS_TASKMASTER, DEFIAS_SQUALLSHAPER],
}

# Each dungeon ends with its boss, fought alone after the regular encounters
BOSSES = {
  "Ragefire Chasm": TARAGAMAN_THE_HUNGERER,
  "Wailing Caverns": MUTANUS_THE_DEVOURER,
  "The Deadmines": EDWIN_VANCLEEF,
}

# How hard each dungeon is, shown on dungeon selection. The enemy stats
# already follow this order; a test keeps it that way.
DUNGEON_TIERS = {
  "Ragefire Chasm": "Easy",
  "Wailing Caverns": "Medium",
  "The Deadmines": "Hard",
}

# Regular enemies get this much more health and attack per encounter after
# the first (encounter 2: +10%, encounter 3: +20%). Bosses are not scaled.
SCALING_PER_ENCOUNTER = 0.10

REGULAR_ENCOUNTERS = 3
BOSS_ENCOUNTER = REGULAR_ENCOUNTERS + 1


def is_boss_encounter(encounter_number):
  return encounter_number == BOSS_ENCOUNTER


def generate_encounter(dungeon, encounter_number):
  if is_boss_encounter(encounter_number):
    return _spawn_boss(dungeon)

  match dungeon:
    case "Ragefire Chasm": encounter_pool = RAGEFIRE_ENCOUNTERS
    case "Wailing Caverns": encounter_pool = WAILING_CAVERNS_ENCOUNTERS
    case "The Deadmines": encounter_pool = DEADMINES_ENCOUNTERS
    case _: return []

  enemies = encounter_pool.get(encounter_number, [])

  if not enemies:
    return []

  enemy_count = random.randint(2, 3)

  # clone so repeated enemies (and later encounters) never share state,
  # and give each one its own behavior so the same enemy type can act
  # differently from fight to fight
  spawned = [enemy.clone() for enemy in random.choices(enemies, k=enemy_count)]
  for enemy in spawned:
    enemy.behavior = roll_behavior()
    scale_for_encounter(enemy, encounter_number)

  return spawned


def scaling_for(encounter_number):
  """The stat multiplier for a regular encounter: 1.0, 1.1, 1.2, ..."""
  return 1 + SCALING_PER_ENCOUNTER * (encounter_number - 1)


def scale_for_encounter(enemy, encounter_number):
  """Raise a spawned enemy's health and attack for later encounters."""
  multiplier = scaling_for(encounter_number)
  enemy.max_health = round(enemy.max_health * multiplier)
  enemy.health = enemy.max_health
  enemy.attack = round(enemy.attack * multiplier)


def _spawn_boss(dungeon):
  boss = BOSSES.get(dungeon)

  if boss is None:
    return []

  spawned = boss.clone()
  spawned.behavior = roll_behavior()
  return [spawned]
