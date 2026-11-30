import pygame

from states import GameState
from lib.colors import WHITE, GOLD
from .base import Screen
from .widgets import draw_text


class MainMenuScreen(Screen):
  OPTIONS = ("Start Game", "Quit Game")

  def __init__(self):
    super().__init__()
    self.menu_selection = 0  # 0 = Start Game, 1 = Quit Game

  def handle_input(self, event, game):
    match event.key:
      case pygame.K_UP | pygame.K_w:
        self.menu_selection -= 1

      case pygame.K_DOWN | pygame.K_s:
        self.menu_selection += 1

      case pygame.K_RETURN:
        self._confirm_selection(game)

    self.menu_selection %= 2

  def _confirm_selection(self, game):
    if self.menu_selection == 0:
      game.state = GameState.TEAM_SELECTION
    elif self.menu_selection == 1:
      game.running = False

  def _choose(self, index, game):
    self.menu_selection = index
    self._confirm_selection(game)

  def _hover(self, index):
    self.menu_selection = index

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 72)
    button_font = pygame.font.Font(None, 42)

    draw_text(screen, title_font, "Warcraft Card Duels", WHITE, (500, 150))

    for index, label in enumerate(self.OPTIONS):
      color = GOLD if index == self.menu_selection else WHITE
      rect = draw_text(screen, button_font, label, color, (500, 350 + index * 100))
      self.add_region(
        rect.inflate(40, 20),
        lambda game, index=index: self._choose(index, game),
        lambda game, index=index: self._hover(index),
      )
