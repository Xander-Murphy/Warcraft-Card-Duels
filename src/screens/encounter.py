import pygame

from states import GameState
from lib.colors import WHITE, GOLD, GRAY
from .base import Screen
from .widgets import draw_status_lines, draw_text


class EncounterScreen(Screen):
  def handle_input(self, event, game):
    if event.key == pygame.K_RETURN:
      self._begin(game)

    elif event.key == pygame.K_ESCAPE:
      self._back(game)

  def _begin(self, game):
    game.start_combat()
    game.state = GameState.COMBAT

  def _back(self, game):
    game.state = GameState.DUNGEON

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 64)
    text_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 28)

    draw_text(screen, title_font, "Enemy Encounter", WHITE, (500, 80))
    draw_text(screen, info_font, game.selected_dungeon, GOLD, (500, 140))

    draw_status_lines(screen, text_font, game.current_enemies, top=210, spacing=50)

    draw_text(screen, info_font, "Your Party", GRAY, (500, 400))
    draw_status_lines(screen, info_font, game.party, top=440, spacing=40)

    self.back_button(screen, info_font, self._back)
    self.button(screen, info_font, "Begin Combat", (500, 580), self._begin)

    draw_text(
      screen, info_font, "Enter: Begin Combat | Escape: Back", GRAY, (500, 640)
    )
