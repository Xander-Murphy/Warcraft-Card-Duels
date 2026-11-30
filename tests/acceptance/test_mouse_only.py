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
