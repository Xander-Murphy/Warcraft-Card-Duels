import os
import unittest

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from game import Game
from hero_data import BRAEKS, GENJO, KORYNE
from states import GameState

BACK = (60, 35)  # the Back button, top left on every screen


class MouseTestCase(unittest.TestCase):

  @classmethod
  def setUpClass(cls):
    pygame.init()
    cls.surface = pygame.display.set_mode((1000, 700))

  @classmethod
  def tearDownClass(cls):
    pygame.quit()

  def setUp(self):
    self.game = Game(self.surface)

  def draw(self):
    self.game.draw()

  def move(self, pos):
    self.draw()
    self.game.handle_mouse(pygame.event.Event(pygame.MOUSEMOTION, pos=pos))

  def click(self, pos, button=1):
    self.draw()
    self.game.handle_mouse(
      pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=button)
    )

  @property
  def screen(self):
    return self.game.screens[self.game.state]


class TestMainMenu(MouseTestCase):

  def test_hovering_an_option_highlights_it(self):
    self.move((500, 450))

    self.assertEqual(self.screen.menu_selection, 1)

  def test_clicking_start_game_opens_team_selection(self):
    self.click((500, 350))

    self.assertEqual(self.game.state, GameState.TEAM_SELECTION)

  def test_clicking_quit_game_stops_the_game(self):
    self.click((500, 450))

    self.assertFalse(self.game.running)


class TestTeamSelection(MouseTestCase):

  def setUp(self):
    super().setUp()
    self.game.state = GameState.TEAM_SELECTION

  def test_hovering_a_hero_shows_their_details(self):
    self.move((150, 250))  # Scatter

    self.assertEqual(self.screen.hero_selection, 2)

  def test_clicking_heroes_toggles_them(self):
    self.click((150, 160))
    self.click((150, 205))
    self.click((150, 160))

    self.assertEqual(self.game.selected_heroes, [GENJO])

  def test_confirm_appears_and_works_once_three_heroes_are_picked(self):
    for y in (160, 205, 250):
      self.click((150, y))

    self.click((500, 585))

    self.assertEqual(self.game.state, GameState.DUNGEON_SELECTION)

  def test_confirm_is_not_clickable_with_fewer_than_three(self):
    self.click((150, 160))

    self.click((500, 585))

    self.assertEqual(self.game.state, GameState.TEAM_SELECTION)

  def test_back_returns_to_the_menu_and_clears_the_team(self):
    self.click((150, 160))

    self.click(BACK)

    self.assertEqual(self.game.state, GameState.MAIN_MENU)
    self.assertEqual(self.game.selected_heroes, [])


class TestDungeonFlow(MouseTestCase):

  def setUp(self):
    super().setUp()
    self.game.selected_heroes = [KORYNE, GENJO, BRAEKS]
    self.game.state = GameState.DUNGEON_SELECTION

  def test_clicking_a_dungeon_selects_it_and_enter_dungeon_starts_the_run(self):
    self.click((500, 380))  # The Deadmines
    self.assertEqual(self.game.selected_dungeon, "The Deadmines")

    self.click((500, 560))

    self.assertEqual(self.game.state, GameState.DUNGEON)
    self.assertEqual(len(self.game.party), 3)

  def test_begin_encounter_then_begin_combat(self):
    self.click((500, 220))
    self.click((500, 560))

    self.click((500, 560))  # Begin Encounter
    self.assertEqual(self.game.state, GameState.ENCOUNTER)

    self.click((500, 580))  # Begin Combat
    self.assertEqual(self.game.state, GameState.COMBAT)
    self.assertIsNotNone(self.game.combat)

  def test_dungeon_selection_back_returns_to_team_selection(self):
    self.click(BACK)

    self.assertEqual(self.game.state, GameState.TEAM_SELECTION)

  def test_back_buttons_step_back(self):
    self.click((500, 220))
    self.click((500, 560))
    self.click((500, 560))

    self.click(BACK)
    self.assertEqual(self.game.state, GameState.DUNGEON)
    self.click(BACK)
    self.assertEqual(self.game.state, GameState.DUNGEON_SELECTION)


class TestEndScreens(MouseTestCase):

  def test_game_over_button_returns_to_the_main_menu(self):
    self.game.state = GameState.GAME_OVER

    self.click((500, 560))

    self.assertEqual(self.game.state, GameState.MAIN_MENU)

  def test_dungeon_cleared_button_returns_to_dungeon_selection(self):
    self.game.state = GameState.GAME_WON

    self.click((500, 560))

    self.assertEqual(self.game.state, GameState.DUNGEON_SELECTION)


class TestStaleClicks(MouseTestCase):

  def test_a_screen_ignores_clicks_until_it_has_been_drawn(self):
    # Visit team selection once so it remembers where its Back button was
    self.game.state = GameState.TEAM_SELECTION
    self.draw()
    self.game.state = GameState.MAIN_MENU

    self.click((500, 350))  # Start Game -> team selection, not drawn yet
    self.assertEqual(self.game.state, GameState.TEAM_SELECTION)

    # Without a draw in between, a click on its old Back button is ignored
    self.game.handle_mouse(
      pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=BACK, button=1)
    )

    self.assertEqual(self.game.state, GameState.TEAM_SELECTION)


class TestMainLoop(MouseTestCase):

  def test_the_loop_runs_frames_until_the_game_stops(self):
    # The loop is async so it can also run in a web browser (pygbag)
    import asyncio

    frames = []

    def update():
      frames.append(self.game.state)
      if len(frames) == 3:
        self.game.running = False

    self.game.update = update
    asyncio.run(self.game.run())

    self.assertEqual(len(frames), 3)
