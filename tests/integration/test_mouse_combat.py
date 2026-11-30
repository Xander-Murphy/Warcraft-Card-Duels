import os
import random
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from combat_controller import AbilitySelection, HeroSelection, TargetSelection
from enemy_behavior import RandomBehavior
from enemy_data import DEFIAS_MINER
from game import Game
from hero_data import BRAEKS, KORYNE, LIORA
from states import GameState

# Where things are drawn with three heroes and two enemies
HERO_AT = {0: (250, 484), 1: (500, 484), 2: (750, 484)}
ENEMY_AT = {0: (375, 145), 1: (625, 145)}
END_ROUND = (880, 635)
CONTINUE = (500, 600)


def ability_at(slot, count):
  spacing = min(250, 950 // count)
  return (500 - (count - 1) * spacing / 2 + slot * spacing, 565)


class MouseCombatTestCase(unittest.TestCase):

  @classmethod
  def setUpClass(cls):
    pygame.init()
    cls.surface = pygame.display.set_mode((1000, 700))

  @classmethod
  def tearDownClass(cls):
    pygame.quit()

  def setUp(self):
    self.game = Game(self.surface)
    self.game.selected_heroes = [BRAEKS, LIORA, KORYNE]
    self.game.selected_dungeon = "The Deadmines"
    self.game.start_run()
    enemies = []
    for seed in range(2):
      enemy = DEFIAS_MINER.clone()
      enemy.behavior = RandomBehavior(random.Random(seed))
      enemies.append(enemy)
    self.game.current_enemies = enemies
    self.game.start_combat()
    self.game.state = GameState.COMBAT

  def mouse(self, kind, pos, button=1):
    self.game.draw()
    if kind == "move":
      event = pygame.event.Event(pygame.MOUSEMOTION, pos=pos)
    else:
      event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=button)
    self.game.handle_mouse(event)

  def click(self, pos, button=1):
    self.mouse("click", pos, button)

  def hover(self, pos):
    self.mouse("move", pos)

  @property
  def combat(self):
    assert self.game.combat is not None
    return self.game.combat

  @property
  def controller(self):
    controller = self.game.screens[GameState.COMBAT].controller
    assert controller is not None
    return controller

  def queue_basic_attacks(self):
    for hero in range(3):
      self.click(HERO_AT[hero])
      count = len(self.controller.selectable_abilities)
      self.click(ability_at(count - 1, count))  # basic attack is last
      self.click(ENEMY_AT[0])


class TestMouseCombat(MouseCombatTestCase):

  def test_hovering_a_hero_highlights_them(self):
    self.hover(HERO_AT[2])

    self.assertEqual(self.controller.hero_index, 2)

  def test_click_hero_then_ability_then_enemy_queues_the_action(self):
    self.click(HERO_AT[0])
    self.assertIsInstance(self.controller.state, AbilitySelection)

    self.click(ability_at(0, 5))  # Heroic Strike
    self.assertIsInstance(self.controller.state, TargetSelection)

    self.hover(ENEMY_AT[1])
    self.assertIs(self.controller.highlighted_target(), self.combat.enemies[1])
    self.click(ENEMY_AT[1])

    action = self.combat.action_for(self.game.party[0])
    assert action is not None
    self.assertEqual(action.ability.name, "Heroic Strike")
    self.assertEqual(action.targets, [self.combat.enemies[1]])

  def test_a_heal_can_target_an_ally_by_clicking_them(self):
    braeks = self.game.party[0]
    braeks.take_damage(50)
    self.click(HERO_AT[1])          # Liora
    self.click(ability_at(0, 4))    # Flash Heal

    self.click(HERO_AT[0])          # heal Braeks

    action = self.combat.action_for(self.game.party[1])
    assert action is not None
    self.assertEqual(action.targets, [braeks])

  def test_right_click_backs_out_like_escape(self):
    self.click(HERO_AT[0])
    self.click(ability_at(0, 5))

    self.click(ENEMY_AT[0], button=3)
    self.assertIsInstance(self.controller.state, AbilitySelection)
    self.click(ENEMY_AT[0], button=3)
    self.assertIsInstance(self.controller.state, HeroSelection)

  def test_end_round_only_works_once_everyone_has_orders(self):
    self.click(END_ROUND)
    self.assertEqual(self.combat.round_number, 1)

    self.queue_basic_attacks()
    self.click(END_ROUND)

    self.assertEqual(self.combat.round_number, 2)

  def test_continue_after_a_win_returns_to_the_dungeon(self):
    for enemy in self.combat.enemies:
      enemy.take_damage(10_000)

    self.click(CONTINUE)

    self.assertEqual(self.game.state, GameState.DUNGEON)
