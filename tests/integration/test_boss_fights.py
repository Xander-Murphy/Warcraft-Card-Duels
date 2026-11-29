import os
import random
import unittest
from unittest import mock

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from combat import Combat
from combat_controller import CombatController
from encounters import generate_encounter
from game import Game
from hero_data import BRAEKS, KORYNE, LIORA, SCATTER, TAMARU, TORVALD, VESK, GENJO
from screens import widgets
from screens.dungeon import DungeonScreen
from states import GameState
from targeting import resolver_for


def play_boss(dungeon, party, seed):
  """Heroes use their strongest ready ability; healers heal the most hurt."""
  random.seed(seed)
  rng = random.Random(seed)
  heroes = [hero.clone() for hero in party]
  combat = Combat(heroes, generate_encounter(dungeon, 4))
  play_out(combat, rng)
  return combat


def play_out(combat, rng):
  """Play a fight to the end; returns True if the heroes won."""
  while not combat.is_over() and combat.round_number <= 60:
    for hero in combat.living_heroes():
      options = sorted(
        (a for a in hero.usable_abilities() if combat.can_queue(hero, a)),
        key=lambda a: -a.power,
      )
      for ability in options:
        resolver = resolver_for(ability.target_type)
        candidates = resolver.candidates(hero, combat.battlefield)
        if not candidates:
          continue
        choice = 0
        if resolver.requires_choice:
          if ability.heals():
            choice = min(
              range(len(candidates)),
              key=lambda i: candidates[i].health / candidates[i].max_health,
            )
          else:
            choice = rng.randrange(len(candidates))
        if combat.queue_action(hero, ability, resolver.resolve(hero, combat.battlefield, choice)):
          break
    combat.plan_enemy_actions()
    combat.resolve_round()

  return combat.heroes_won()


class TestBossBalance(unittest.TestCase):
  PARTIES = [[KORYNE, GENJO, BRAEKS], [TORVALD, LIORA, VESK], [SCATTER, TAMARU, TORVALD]]

  def win_rate(self, dungeon):
    fights = [play_boss(dungeon, p, s) for p in self.PARTIES for s in range(10)]
    for combat in fights:
      self.assertTrue(combat.is_over())
    return sum(c.heroes_won() for c in fights) / len(fights)

  def test_a_healthy_party_can_beat_every_boss(self):
    for dungeon in ("Ragefire Chasm", "Wailing Caverns", "The Deadmines"):
      with self.subTest(dungeon=dungeon):
        self.assertGreater(self.win_rate(dungeon), 0.5)

  def damage_to_party(self, dungeon):
    fights = [play_boss(dungeon, p, s) for p in self.PARTIES for s in range(10)]
    return sum(
      hero.max_health - hero.health for c in fights for hero in c.heroes
    ) / len(fights)

  def test_bosses_hurt_more_from_easy_to_hard(self):
    damage = [
      self.damage_to_party(d)
      for d in ("Ragefire Chasm", "Wailing Caverns", "The Deadmines")
    ]

    self.assertEqual(damage, sorted(damage))

  def test_boss_fights_last_several_rounds(self):
    combat = play_boss("The Deadmines", [KORYNE, GENJO, BRAEKS], 0)

    self.assertGreaterEqual(combat.round_number, 4)


class TestBossOnScreen(unittest.TestCase):

  @classmethod
  def setUpClass(cls):
    pygame.init()
    cls.surface = pygame.display.set_mode((1000, 700))

  @classmethod
  def tearDownClass(cls):
    pygame.quit()

  def setUp(self):
    self.game = Game(None)
    self.game.selected_heroes = [KORYNE, GENJO, BRAEKS]
    self.game.selected_dungeon = "The Deadmines"
    self.game.start_run()

  def drawn(self):
    shown = []
    original = widgets.draw_text

    def record(surface, font, text, color, center):
      shown.append(text)
      original(surface, font, text, color, center)

    with mock.patch("screens.dungeon.draw_text", record):
      DungeonScreen().draw(self.surface, self.game)
    return shown

  def test_dungeon_screen_announces_the_boss_before_the_fourth_fight(self):
    self.game.current_encounter = 3

    shown = self.drawn()

    self.assertIn("Encounter 4 / 4 - Boss", shown)
    self.assertIn("Edwin VanCleef awaits...", shown)

  def test_regular_encounters_are_not_labelled_boss(self):
    self.assertIn("Encounter 1 / 4", self.drawn())

  def test_both_intents_are_shown_for_an_enemy_that_acts_twice(self):
    # No boss acts twice right now, but the screen still supports it
    random.seed(1)
    boss = generate_encounter("The Deadmines", 4)[0]
    boss.actions_per_round = 2
    combat = Combat([h.clone() for h in (KORYNE, GENJO)], [boss])
    combat.plan_enemy_actions()
    controller = CombatController(combat)

    intent = controller.intent_text(combat.enemies[0])

    self.assertEqual(intent.count(" -> "), 2)
    self.assertIn(" | ", intent)


class TestDungeonDifficulty(unittest.TestCase):
  """Full runs (three waves, then the boss) with damage carrying over."""

  PARTIES = [
    [KORYNE, GENJO, BRAEKS], [TORVALD, LIORA, VESK],
    [SCATTER, TAMARU, TORVALD], [BRAEKS, LIORA, KORYNE],
  ]

  def clear_rate(self, dungeon):
    won = runs = 0
    for party in self.PARTIES:
      for seed in range(10):
        random.seed(seed)
        rng = random.Random(seed)
        game = Game(None)
        game.selected_heroes = party
        game.selected_dungeon = dungeon
        game.start_run()
        while game.state not in (GameState.GAME_WON, GameState.GAME_OVER):
          game.current_enemies = generate_encounter(dungeon, game.current_encounter + 1)
          game.start_combat()
          game.finish_combat(play_out(game.combat, rng))
        won += game.state is GameState.GAME_WON
        runs += 1
    return won / runs

  def test_runs_get_harder_from_easy_to_hard(self):
    rates = [
      self.clear_rate(d)
      for d in ("Ragefire Chasm", "Wailing Caverns", "The Deadmines")
    ]

    self.assertEqual(rates, sorted(rates, reverse=True))
    # These simple simulated heroes clear about 90% / 72% / 47%; real players
    # do better. The ceilings catch a change that makes a dungeon much easier.
    self.assertLess(rates[1], 0.8)   # Wailing Caverns stays Medium
    self.assertLess(rates[2], 0.55)  # The Deadmines stays Hard
