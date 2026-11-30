import os
import unittest
from unittest import mock

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from game import Game
from screens.dungeon_selection import DungeonSelectionScreen
from states import GameState


class TestDungeonSelectionTiers(unittest.TestCase):

  @classmethod
  def setUpClass(cls):
    pygame.init()
    cls.surface = pygame.display.set_mode((1000, 700))

  @classmethod
  def tearDownClass(cls):
    pygame.quit()

  def test_each_dungeon_is_listed_with_its_tier(self):
    game = Game(None)
    game.state = GameState.DUNGEON_SELECTION
    shown = []
    real_font = pygame.font.Font

    class RecordingFont:
      def __init__(self, *args):
        self.font = real_font(*args)

      def render(self, text, *args):
        shown.append(text)
        return self.font.render(text, *args)

      def __getattr__(self, name):
        return getattr(self.font, name)

    with mock.patch("pygame.font.Font", RecordingFont):
      DungeonSelectionScreen().draw(self.surface, game)

    self.assertIn("1. Ragefire Chasm (Easy)", shown)
    self.assertIn("2. Wailing Caverns (Medium)", shown)
    self.assertIn("3. The Deadmines (Hard)", shown)
