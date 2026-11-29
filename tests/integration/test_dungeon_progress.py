import unittest

import pygame

from game import Game
from hero_data import BRAEKS, GENJO, KORYNE
from screens.end_screens import GameOverScreen, GameWonScreen
from states import GameState


def press_enter(screen, game):
  screen.handle_input(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN), game)


class TestFinishCombat(unittest.TestCase):

  def setUp(self):
    self.game = Game(None)
    self.game.selected_heroes = [KORYNE, GENJO, BRAEKS]
    self.game.selected_dungeon = "Wailing Caverns"
    self.game.start_run()
    self.game.state = GameState.COMBAT

  def test_winning_an_encounter_counts_it_and_returns_to_the_dungeon(self):
    self.game.finish_combat(True)

    self.assertEqual(self.game.current_encounter, 1)
    self.assertEqual(self.game.state, GameState.DUNGEON)

  def test_winning_the_last_encounter_wins_the_dungeon(self):
    self.game.current_encounter = self.game.total_encounters - 1

    self.game.finish_combat(True)

    self.assertEqual(self.game.state, GameState.GAME_WON)

  def test_losing_ends_the_run_without_counting_the_encounter(self):
    self.game.finish_combat(False)

    self.assertEqual(self.game.current_encounter, 0)
    self.assertEqual(self.game.state, GameState.GAME_OVER)

  def test_the_fight_is_cleared_either_way(self):
    self.game.start_combat()

    self.game.finish_combat(True)

    self.assertIsNone(self.game.combat)

  def test_the_party_carries_cooldowns_and_deaths_into_the_next_fight(self):
    _, genjo, braeks = self.game.party
    genjo.abilities[0].use()
    braeks.take_damage(10_000)

    self.game.finish_combat(True)

    self.assertGreater(self.game.party[1].abilities[0].current_cooldown, 0)
    self.assertFalse(self.game.party[2].is_alive())

  def test_survivors_recover_thirty_percent_of_their_health_after_a_win(self):
    koryne = self.game.party[0]
    koryne.take_damage(60)  # 75 max, so 15 left after defense
    hurt = koryne.health

    self.game.finish_combat(True)

    self.assertEqual(koryne.health, hurt + round(75 * 0.30))
    self.assertEqual(self.game.last_recovery["Koryne"], round(75 * 0.30))

  def test_recovery_never_goes_past_max_health(self):
    scratched = self.game.party[1]
    scratched.take_damage(5)

    self.game.finish_combat(True)

    self.assertEqual(scratched.health, scratched.max_health)

  def test_defeated_heroes_get_back_up_right_before_the_boss(self):
    braeks = self.game.party[2]
    braeks.take_damage(10_000)
    self.game.current_encounter = 2  # winning encounter 3; the boss is next

    self.game.finish_combat(True)

    self.assertTrue(braeks.is_alive())
    self.assertEqual(braeks.health, round(115 * 0.15))
    self.assertEqual(self.game.last_revived, ["Braeks"])
    self.assertNotIn("Braeks", self.game.last_recovery)  # revived, not healed

  def test_a_revived_hero_has_second_wind_for_one_round(self):
    from effects_data import POISON
    from lib.types import SpellSchool

    braeks = self.game.party[2]
    braeks.add_effect(POISON.clone())
    braeks.take_damage(10_000)
    self.game.current_encounter = 2

    self.game.finish_combat(True)

    self.assertEqual([e.name for e in braeks.active_effects], ["Second Wind"])
    self.assertEqual(braeks.get_resistance(SpellSchool.PHYSICAL), 30)
    braeks.end_round()
    self.assertEqual(braeks.get_resistance(SpellSchool.PHYSICAL), 0)

  def test_defeated_heroes_do_not_recover(self):
    braeks = self.game.party[2]
    braeks.take_damage(10_000)

    self.game.finish_combat(True)

    self.assertFalse(braeks.is_alive())
    self.assertNotIn("Braeks", self.game.last_recovery)
    self.assertEqual(self.game.last_revived, [])  # only before the boss

  def test_no_recovery_after_a_loss_or_the_final_win(self):
    koryne = self.game.party[0]
    koryne.take_damage(30)
    hurt = koryne.health

    self.game.finish_combat(False)
    self.assertEqual(koryne.health, hurt)

    self.game.start_run()
    koryne = self.game.party[0]
    koryne.take_damage(30)
    hurt = koryne.health
    self.game.current_encounter = self.game.total_encounters - 1
    self.game.finish_combat(True)
    self.assertEqual(koryne.health, hurt)

  def test_starting_a_new_run_resets_progress_and_heals_the_party(self):
    self.game.finish_combat(True)
    self.game.party[0].take_damage(30)

    self.game.start_run()

    self.assertEqual(self.game.current_encounter, 0)
    self.assertEqual(self.game.party[0].health, self.game.party[0].max_health)


class TestEndScreens(unittest.TestCase):

  def setUp(self):
    self.game = Game(None)
    self.game.selected_heroes = [KORYNE]
    self.game.selected_dungeon = "The Deadmines"
    self.game.start_run()

  def test_game_over_enter_returns_to_the_main_menu(self):
    self.game.state = GameState.GAME_OVER

    press_enter(GameOverScreen(), self.game)

    self.assertEqual(self.game.state, GameState.MAIN_MENU)

  def test_dungeon_cleared_enter_returns_to_dungeon_selection(self):
    self.game.state = GameState.GAME_WON

    press_enter(GameWonScreen(), self.game)

    self.assertEqual(self.game.state, GameState.DUNGEON_SELECTION)

  def test_other_keys_do_not_leave_the_screen(self):
    self.game.state = GameState.GAME_OVER

    GameOverScreen().handle_input(
      pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE), self.game
    )

    self.assertEqual(self.game.state, GameState.GAME_OVER)

  def test_both_screens_are_registered_with_the_game(self):
    self.assertIsInstance(self.game.screens[GameState.GAME_OVER], GameOverScreen)
    self.assertIsInstance(self.game.screens[GameState.GAME_WON], GameWonScreen)

  def test_both_screens_draw_the_party_without_error(self):
    surface = pygame.Surface((1000, 700))
    pygame.font.init()
    self.game.party[0].take_damage(10_000)

    for screen in (GameOverScreen(), GameWonScreen()):
      screen.draw(surface, self.game)
