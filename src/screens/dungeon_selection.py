import pygame

from states import GameState
from lib.colors import WHITE, GOLD, GREEN, GRAY
from .base import Screen
from encounters import DUNGEON_TIERS
from .widgets import draw_text


class DungeonSelectionScreen(Screen):
  def __init__(self):
    super().__init__()
    self.dungeon_selection = 0

  def handle_input(self, event, game):
    match event.key:
      case pygame.K_UP | pygame.K_w:
        self.dungeon_selection -= 1

      case pygame.K_DOWN | pygame.K_s:
        self.dungeon_selection += 1

      case pygame.K_SPACE:
        self._select(game)

      case pygame.K_RETURN:
        self._confirm(game)

      case pygame.K_ESCAPE:
        self._back(game)

    self.dungeon_selection %= len(game.available_dungeons)

  def _select(self, game):
    game.selected_dungeon = game.available_dungeons[self.dungeon_selection]

  def _confirm(self, game):
    if game.selected_dungeon is not None:
      game.start_run()
      game.state = GameState.DUNGEON

  def _back(self, game):
    game.state = GameState.TEAM_SELECTION

  def _click_dungeon(self, index, game):
    self.dungeon_selection = index
    self._select(game)

  def _hover_dungeon(self, index):
    self.dungeon_selection = index

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 64)
    dungeon_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 28)

    title = title_font.render("Select Your Dungeon", True, WHITE)
    title_rect = title.get_rect(center=(500, 80))
    screen.blit(title, title_rect)

    for index, dungeon in enumerate(game.available_dungeons):
      if index == self.dungeon_selection:
        dungeon_color = GOLD
      elif dungeon == game.selected_dungeon:
        dungeon_color = GREEN
      else:
        dungeon_color = WHITE

      dungeon_text = dungeon_font.render(
        f"{index + 1}. {dungeon} ({DUNGEON_TIERS.get(dungeon, '?')})",
        True, dungeon_color
      )
      dungeon_rect = dungeon_text.get_rect(center=(500, 220 + index * 80))
      screen.blit(dungeon_text, dungeon_rect)
      self.add_region(
        dungeon_rect.inflate(40, 24),
        lambda game, index=index: self._click_dungeon(index, game),
        lambda game, index=index: self._hover_dungeon(index),
      )

    if game.selected_dungeon is None:
      selected_text = "Selected Dungeon: None"
    else:
      selected_text = f"Selected Dungeon: {game.selected_dungeon}"

    selected_surface = info_font.render(selected_text, True, WHITE)
    selected_rect = selected_surface.get_rect(center=(500, 480))
    screen.blit(selected_surface, selected_rect)

    self.back_button(screen, info_font, self._back)
    if game.selected_dungeon is not None:
      self.button(screen, info_font, "Enter Dungeon", (500, 560), self._confirm)

    draw_text(
      screen, info_font,
      "Arrow Keys or W and S: Move | Space or Click: Select | Enter: Confirm",
      GRAY, (500, 640)
    )