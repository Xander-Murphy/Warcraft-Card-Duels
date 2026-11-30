import pygame

from states import GameState
from lib.colors import WHITE, GOLD, GREEN, GRAY, RED
from .base import Screen
from .widgets import draw_status_lines, draw_text


class EndScreen(Screen):
  """A full-screen result with a short party summary; Enter moves on.

  Subclasses only say what to show and where Enter leads, so a new ending
  (for example a boss victory) is one more small subclass.
  """

  title: str = ""
  title_color = WHITE
  next_state = GameState.MAIN_MENU
  prompt = "Enter: Continue"
  button_label = "Continue"

  def subtitle(self, game) -> str:
    return ""

  def handle_input(self, event, game):
    if event.key == pygame.K_RETURN:
      self._continue(game)

  def _continue(self, game):
    game.state = self.next_state

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 96)
    text_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 28)

    draw_text(screen, title_font, self.title, self.title_color, (500, 120))
    draw_text(screen, text_font, self.subtitle(game), GOLD, (500, 200))

    draw_status_lines(screen, text_font, game.party, top=300, spacing=50)

    self.button(screen, info_font, self.button_label, (500, 560), self._continue)
    draw_text(screen, info_font, self.prompt, GRAY, (500, 630))


class GameOverScreen(EndScreen):
  title = "GAME OVER"
  title_color = RED
  next_state = GameState.MAIN_MENU
  prompt = "Enter: Main Menu"
  button_label = "Main Menu"

  def subtitle(self, game) -> str:
    cleared = game.current_encounter
    return f"Your party fell in {game.selected_dungeon} ({cleared}/{game.total_encounters} cleared)"


class GameWonScreen(EndScreen):
  title = "DUNGEON CLEARED"
  title_color = GREEN
  next_state = GameState.DUNGEON_SELECTION
  prompt = "Enter: Choose Another Dungeon"
  button_label = "Choose Another Dungeon"

  def subtitle(self, game) -> str:
    return f"You conquered {game.selected_dungeon}!"