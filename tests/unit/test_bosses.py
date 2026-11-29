import random
import unittest

from characters import Character
from combat import Combat
from enemy_behavior import RandomBehavior
from enemy_data import EDWIN_VANCLEEF, MUTANUS_THE_DEVOURER, TARAGAMAN_THE_HUNGERER
from encounters import BOSSES, generate_encounter, is_boss_encounter
from hero_data import BRAEKS, KORYNE

ALL_BOSSES = [TARAGAMAN_THE_HUNGERER, MUTANUS_THE_DEVOURER, EDWIN_VANCLEEF]


def hero(name="Hero"):
  return Character(name, "Test", 1_000, 0, 0, 5)


def boss_fight(boss=EDWIN_VANCLEEF, seed=0, heroes=None):
  """A fight against a copy of `boss` that has been given two actions a
  round. No boss uses two actions right now, but the rules still support it."""
  spawned = boss.clone()
  spawned.actions_per_round = 2
  spawned.behavior = RandomBehavior(random.Random(seed))
  return Combat(heroes or [hero("A"), hero("B")], [spawned]), spawned


class TestBossData(unittest.TestCase):

  def test_each_boss_has_three_abilities_and_acts_once(self):
    for boss in ALL_BOSSES:
      with self.subTest(boss=boss.name):
        self.assertEqual(len(boss.abilities), 3)
        self.assertEqual(boss.actions_per_round, 1)
        self.assertTrue(boss.is_boss())
        self.assertEqual(boss.character_class, "Boss")

  def test_boss_health_rises_with_the_dungeon_tier(self):
    self.assertEqual([b.max_health for b in ALL_BOSSES], [220, 390, 441])

  def test_regular_enemies_and_heroes_still_act_once(self):
    from enemy_data import DEFIAS_MINER

    self.assertEqual(DEFIAS_MINER.actions_per_round, 1)
    self.assertFalse(DEFIAS_MINER.is_boss())
    self.assertEqual(KORYNE.actions_per_round, 1)


class TestBossEncounter(unittest.TestCase):

  def test_the_fourth_encounter_is_the_boss_alone(self):
    for dungeon, boss in BOSSES.items():
      with self.subTest(dungeon=dungeon):
        spawned = generate_encounter(dungeon, 4)

        self.assertEqual([enemy.name for enemy in spawned], [boss.name])
        self.assertIsNot(spawned[0], boss)

  def test_only_encounter_four_is_a_boss_encounter(self):
    self.assertEqual([is_boss_encounter(n) for n in (1, 2, 3, 4)], [False] * 3 + [True])


class TestEnemiesThatActTwice(unittest.TestCase):

  def test_a_boss_plans_two_actions_a_round(self):
    for seed in range(20):
      with self.subTest(seed=seed):
        combat, boss = boss_fight(seed=seed)

        planned = combat.plan_enemy_actions()

        self.assertEqual(len(planned), 2)
        self.assertEqual(len(combat.actions_for(boss)), 2)

  def test_a_boss_never_queues_the_same_ability_twice_in_a_round(self):
    for seed in range(40):
      with self.subTest(seed=seed):
        combat, boss = boss_fight(seed=seed)
        combat.plan_enemy_actions()
        specials = [
          a.ability for a in combat.actions_for(boss) if a.ability.cooldown > 0
        ]

        self.assertEqual(len(specials), len(set(map(id, specials))))

  def test_the_basic_attack_may_be_queued_twice(self):
    combat, boss = boss_fight()
    target = combat.heroes[0]

    self.assertIsNotNone(combat.queue_action(boss, boss.basic_attack, [target]))
    self.assertIsNotNone(combat.queue_action(boss, boss.basic_attack, [target]))
    self.assertIsNone(combat.queue_action(boss, boss.basic_attack, [target]))

  def test_a_third_action_is_refused(self):
    combat, boss = boss_fight()
    target = combat.heroes[0]
    for ability in boss.abilities[:2]:
      combat.queue_action(boss, ability, [target])

    self.assertIsNone(combat.queue_action(boss, boss.abilities[2], [target]))

  def test_both_actions_happen_when_the_round_resolves(self):
    a, b = hero("A"), hero("B")
    combat, boss = boss_fight(heroes=[a, b])
    combat.plan_enemy_actions()
    combat.queue_action(a, a.basic_attack, [boss])
    combat.queue_action(b, b.basic_attack, [boss])

    log = [r.description for r in combat.resolve_round()]

    self.assertGreaterEqual(sum(line.startswith("Edwin VanCleef") for line in log), 2)

  def test_a_boss_plans_one_action_by_default(self):
    spawned = EDWIN_VANCLEEF.clone()
    spawned.behavior = RandomBehavior(random.Random(0))
    combat = Combat([hero("A"), hero("B")], [spawned])

    self.assertEqual(len(combat.plan_enemy_actions()), 1)

  def test_heroes_still_get_only_one_action(self):
    braeks = BRAEKS.clone()
    combat, boss = boss_fight(heroes=[braeks])
    combat.queue_action(braeks, braeks.basic_attack, [boss])

    self.assertIsNone(combat.queue_action(braeks, braeks.abilities[0], [boss]))
