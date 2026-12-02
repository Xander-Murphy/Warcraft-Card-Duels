import asyncio

import pygame

from states import GameState
from lib.colors import BACKGROUND
from screens.main_menu import MainMenuScreen
from screens.team_selection import TeamSelectionScreen
from screens.dungeon_selection import DungeonSelectionScreen
from screens.dungeon import DungeonScreen
from screens.encounter import EncounterScreen
from hero_data import *
from screens.combat import CombatScreen
from screens.end_screens import GameOverScreen, GameWonScreen
from combat import Combat
from encounters import BOSS_ENCOUNTER
from effects_data import SECOND_WIND
from lib.balance import RECOVERY_BETWEEN_FIGHTS, REVIVE_BEFORE_BOSS


class Game:
  def __init__(self, screen):
    self.screen = screen
    self.running = True
    self.state = GameState.MAIN_MENU
    self.drawn_state = None  # the state shown by the last draw()

    # shared game data — not tied to any one screen
    self.available_heroes = [
      KORYNE, GENJO, SCATTER, BRAEKS, LIORA, TORVALD, VESK, TAMARU
    ]
    self.selected_heroes = []  # heroes the player picks for their team
    self.party = []  # cloned copies of those heroes used in a dungeon run

    self.available_dungeons = ["Ragefire Chasm", "Wailing Caverns", "The Deadmines"]
    self.selected_dungeon: str | None = None

    self.current_encounter = 0
    self.total_encounters = BOSS_ENCOUNTER
    self.current_enemies = []
    self.combat = None  # the fight in progress (a Combat), if any

    # one screen instance per state; each owns its own UI-only state
    # (cursor position, etc.) and reads/writes the shared data above.
    self.screens = {
      GameState.MAIN_MENU: MainMenuScreen(),
      GameState.TEAM_SELECTION: TeamSelectionScreen(),
      GameState.DUNGEON_SELECTION: DungeonSelectionScreen(),
      GameState.DUNGEON: DungeonScreen(),
      GameState.ENCOUNTER: EncounterScreen(),
      GameState.COMBAT: CombatScreen(),
      GameState.GAME_OVER: GameOverScreen(),
      GameState.GAME_WON: GameWonScreen()
    }

  def start_run(self):
    """Begin a dungeon run with fresh copies of the selected heroes."""
    self.party = [hero.clone() for hero in self.selected_heroes]
    self.current_encounter = 0
    self.current_enemies = []
    self.last_recovery = {}
    self.last_revived = []
    self.last_recovery = {}  # hero name -> health recovered after the last fight
    self.last_revived = []  # names of heroes revived before the boss

  def start_combat(self):
    """Begin a fight between the party and the current encounter's enemies."""
    self.combat = Combat(self.party, self.current_enemies)

  def end_combat(self):
    self.combat = None

  def finish_combat(self, heroes_won):
    """End the current fight and move the run on.

    A loss ends the run. A win counts the encounter as cleared: the dungeon is
    won once the last encounter is cleared, otherwise the party goes back to
    the dungeon for the next one, where surviving heroes recover part of
    their health. Cooldowns and effects carry over into the next fight.
    """
    self.end_combat()

    if not heroes_won:
      self.state = GameState.GAME_OVER
      return

    self.current_encounter += 1

    if self.current_encounter >= self.total_encounters:
      self.state = GameState.GAME_WON
    else:
      self.recover_party()
      self.state = GameState.DUNGEON

  def recover_party(self):
    """Surviving heroes regain part of their max health between fights.

    Right before the boss, defeated heroes also get back up (see
    revive_for_boss). Survivors heal first, so the revived aren't counted.
    """
    self.last_recovery = {
      hero.name: hero.heal(round(hero.max_health * RECOVERY_BETWEEN_FIGHTS))
      for hero in self.party
      if hero.is_alive()
    }
    self.last_revived = []

    if self.current_encounter + 1 == BOSS_ENCOUNTER:
      self.revive_for_boss()

  def revive_for_boss(self):
    """Defeated heroes return with a little health and a Second Wind."""
    for hero in self.party:
      if hero.revive(round(hero.max_health * REVIVE_BEFORE_BOSS)):
        hero.add_effect(SECOND_WIND.clone())
        self.last_revived.append(hero.name)

  def handle_events(self):
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        self.running = False

      elif event.type == pygame.KEYDOWN:
        current_screen = self.screens.get(self.state)
        if current_screen:
          current_screen.handle_input(event, self)

      else:
        self.handle_mouse(event)

  def handle_mouse(self, event):
    """Send mouse movement and clicks to the current screen.

    Clickable regions are recorded while a screen draws, so a screen that
    hasn't been drawn since the state changed ignores the mouse until it is.
    """
    current_screen = self.screens.get(self.state)
    if current_screen is None or self.drawn_state is not self.state:
      return

    if event.type == pygame.MOUSEMOTION:
      current_screen.handle_hover(event.pos, self)
    elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
      current_screen.handle_click(event.pos, self)
    elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
      current_screen.handle_right_click(event.pos, self)

  def update(self):
    pass

  def draw(self):
    self.screen.fill(BACKGROUND)
    self.drawn_state = self.state

    current_screen = self.screens.get(self.state)
    if current_screen:
      current_screen.draw(self.screen, self)

  async def run(self):
    """The main loop. It's async so it also runs in a web browser: each
    frame awaits once, which hands control back to the browser."""
    clock = pygame.time.Clock()

    while self.running:
      self.handle_events()
      self.update()
      self.draw()

      pygame.display.flip()
      clock.tick(60)
      await asyncio.sleep(0)
