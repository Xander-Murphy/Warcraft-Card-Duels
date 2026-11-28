import random
import unittest

from encounters import (
  BOSSES, DEADMINES_ENCOUNTERS, DUNGEON_TIERS, RAGEFIRE_ENCOUNTERS,
  WAILING_CAVERNS_ENCOUNTERS, generate_encounter, scaling_for,
)
from enemy_data import DEFIAS_MINER


def average(values):
  values = list(values)
  return sum(values) / len(values)


class TestEncounterScaling(unittest.TestCase):

  def test_multiplier_is_plus_ten_percent_per_encounter(self):
    self.assertEqual([scaling_for(n) for n in (1, 2, 3)], [1.0, 1.1, 1.2])

  def test_spawned_enemies_get_more_health_and_attack_in_later_encounters(self):
    prototypes = {e.name: e for pool in DEADMINES_ENCOUNTERS.values() for e in pool}

    for number, multiplier in ((1, 1.0), (2, 1.1), (3, 1.2)):
      random.seed(number)
      for enemy in generate_encounter("The Deadmines", number):
        base = prototypes[enemy.name]
        with self.subTest(encounter=number, enemy=enemy.name):
          self.assertEqual(enemy.max_health, round(base.max_health * multiplier))
          self.assertEqual(enemy.health, enemy.max_health)
          self.assertEqual(enemy.attack, round(base.attack * multiplier))

  def test_scaling_never_touches_the_prototypes(self):
    for _ in range(20):
      generate_encounter("The Deadmines", 1)
      generate_encounter("The Deadmines", 3)

    self.assertEqual((DEFIAS_MINER.max_health, DEFIAS_MINER.attack), (47, 12))

  def test_bosses_are_not_scaled(self):
    for dungeon, boss in BOSSES.items():
      with self.subTest(dungeon=dungeon):
        spawned = generate_encounter(dungeon, 4)[0]
        self.assertEqual(
          (spawned.max_health, spawned.attack), (boss.max_health, boss.attack)
        )


class TestDungeonTiers(unittest.TestCase):

  def test_every_dungeon_has_a_tier(self):
    self.assertEqual(
      DUNGEON_TIERS,
      {"Ragefire Chasm": "Easy", "Wailing Caverns": "Medium", "The Deadmines": "Hard"},
    )

  def test_enemy_stats_follow_the_tier_order(self):
    order = [RAGEFIRE_ENCOUNTERS, WAILING_CAVERNS_ENCOUNTERS, DEADMINES_ENCOUNTERS]
    pools = [[e for pool in enc.values() for e in pool] for enc in order]

    attack = [average(e.attack for e in pool) for pool in pools]
    health = [average(e.max_health for e in pool) for pool in pools]
    bosses = [BOSSES[d].max_health for d in DUNGEON_TIERS]

    self.assertEqual(attack, sorted(attack))
    self.assertEqual(health, sorted(health))
    self.assertEqual(bosses, sorted(bosses))
