import pygame

from states import GameState
from lib.colors import WHITE, GOLD, GREEN, GRAY
from .base import Screen
from .hero_details import HeroDetails
from .widgets import draw_text


class TeamSelectionScreen(Screen):
  def __init__(self):
    super().__init__()
    self.hero_selection = 0
    self.details = HeroDetails()

  def handle_input(self, event, game):
    match event.key:
      case pygame.K_UP | pygame.K_w:
        self.hero_selection -= 1

      case pygame.K_DOWN | pygame.K_s:
        self.hero_selection += 1

      case pygame.K_SPACE:
        self._toggle_hero(game)

      case pygame.K_RETURN:
        self._confirm(game)

      case pygame.K_ESCAPE:
        self._back(game)

    self.hero_selection %= len(game.available_heroes)

  def _confirm(self, game):
    if len(game.selected_heroes) == 3:
      game.state = GameState.DUNGEON_SELECTION

  def _back(self, game):
    game.state = GameState.MAIN_MENU
    game.selected_heroes.clear()

  def _click_hero(self, index, game):
    self.hero_selection = index
    self._toggle_hero(game)

  def _hover_hero(self, index):
    self.hero_selection = index

  def _toggle_hero(self, game):
    hero = game.available_heroes[self.hero_selection]

    if hero in game.selected_heroes:
      game.selected_heroes.remove(hero)
    elif len(game.selected_heroes) < 3:
      game.selected_heroes.append(hero)

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 64)
    hero_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 28)

    title = title_font.render("Select Your Team", True, WHITE)
    title_rect = title.get_rect(center=(500, 80))
    screen.blit(title, title_rect)

    for index, hero in enumerate(game.available_heroes):
      if index == self.hero_selection:
        hero_color = GOLD
      elif hero in game.selected_heroes:
        hero_color = GREEN
      else:
        hero_color = WHITE

      hero_text = hero_font.render(f"{index + 1}. {hero.name}", True, hero_color)
      hero_rect = hero_text.get_rect(midleft=(80, 160 + index * 45))
      screen.blit(hero_text, hero_rect)
      self.add_region(
        pygame.Rect(60, hero_rect.top - 6, 300, hero_rect.height + 12),
        lambda game, index=index: self._click_hero(index, game),
        lambda game, index=index: self._hover_hero(index),
      )

    # Stats and abilities of the hero under the cursor
    highlighted = game.available_heroes[self.hero_selection]
    self.details.draw(screen, highlighted, (420, 150))

    team_text = hero_font.render(
      f"Your Team: {len(game.selected_heroes)} / 3", True, WHITE
    )
    team_rect = team_text.get_rect(center=(500, 540))
    screen.blit(team_text, team_rect)

    self.back_button(screen, info_font, self._back)
    if len(game.selected_heroes) == 3:
      self.button(screen, info_font, "Confirm", (500, 585), self._confirm)

    draw_text(
      screen, info_font,
      "Arrow Keys or WASD: Move | Space or Click: Select | Enter: Confirm",
      GRAY, (500, 650)
    )