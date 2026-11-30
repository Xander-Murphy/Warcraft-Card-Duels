"""A player who never touches the keyboard can get from the menu into a
fight using only the mouse."""
import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from game import Game
from states import GameState


class TestMouseOnlyStart(unittest.TestCase):

  def setUp(self):
    pygame.init()
    self.addCleanup(pygame.quit)
    self.game = Game(pygame.display.set_mode((1000, 700)))

  def click(self, pos):
    self.game.draw()
    self.game.handle_mouse(
      pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1)
    )

  def test_menu_to_combat_with_clicks_only(self):
    self.click((500, 350))                 # Start Game
    for y in (160, 340, 430):              # Koryne, Liora, Vesk
      self.click((150, y))
    self.click((500, 585))                 # Confirm
    self.click((500, 300))                 # Wailing Caverns
    self.click((500, 560))                 # Enter Dungeon
    self.click((500, 560))                 # Begin Encounter
    self.click((500, 580))                 # Begin Combat

    self.assertEqual(self.game.state, GameState.COMBAT)
    self.assertEqual(
      [hero.name for hero in self.game.party], ["Koryne", "Liora", "Vesk"]
    )
    self.assertEqual(self.game.selected_dungeon, "Wailing Caverns")

  def test_a_whole_fight_can_be_won_with_clicks_only(self):
    self.test_menu_to_combat_with_clicks_only()
    combat = self.game.combat
    assert combat is not None
    for enemy in combat.enemies:
      enemy.health = 1  # keep the fight short and certain

    hero_at = {0: (250, 484), 1: (500, 484), 2: (750, 484)}
    enemy_x = {1: [500], 2: [375, 625], 3: [250, 500, 750]}[len(combat.enemies)]
    for index in range(3):
      count = len(combat.heroes[index].abilities) + 1
      spacing = min(250, 950 // count)
      basic_attack = (500 - (count - 1) * spacing / 2 + (count - 1) * spacing, 565)
      self.click(hero_at[index])
      self.click(basic_attack)
      self.click((enemy_x[index % len(enemy_x)], 145))

    self.click((880, 635))  # End Round
    self.assertTrue(combat.is_over())

    self.click((500, 600))  # Continue
    self.assertEqual(self.game.state, GameState.DUNGEON)
    self.assertEqual(self.game.current_encounter, 1)
