import pygame

from states import GameState
from lib.colors import WHITE, GOLD, GRAY, GREEN, RED
from .base import Screen
from .widgets import draw_status_lines, draw_text
from encounters import BOSSES, generate_encounter, is_boss_encounter
from lib.balance import RECOVERY_BETWEEN_FIGHTS


class DungeonScreen(Screen):
  def handle_input(self, event, game):
    if event.key == pygame.K_RETURN:
      self._begin(game)

    elif event.key == pygame.K_ESCAPE:
      self._back(game)

  def _begin(self, game):
    game.current_enemies = generate_encounter(
      game.selected_dungeon, game.current_encounter + 1
    )
    game.state = GameState.ENCOUNTER

  def _back(self, game):
    game.state = GameState.DUNGEON_SELECTION

  def draw(self, screen, game):
    self.begin_regions()
    title_font = pygame.font.Font(None, 64)
    text_font = pygame.font.Font(None, 36)
    info_font = pygame.font.Font(None, 28)

    draw_text(screen, title_font, game.selected_dungeon, WHITE, (500, 80))
    next_encounter = game.current_encounter + 1
    boss_next = is_boss_encounter(next_encounter)

    progress = f"Encounter {next_encounter} / {game.total_encounters}"
    if boss_next:
      progress += " - Boss"
    draw_text(screen, text_font, progress, GOLD, (500, 150))

    # Damage carries over between fights, so show where the party stands
    draw_text(screen, info_font, "Your Party", GRAY, (500, 230))
    draw_status_lines(screen, text_font, game.party, top=270, spacing=45)

    # After a win, say that the survivors caught their breath
    if game.current_encounter > 0 and game.last_recovery:
      percent = round(RECOVERY_BETWEEN_FIGHTS * 100)
      draw_text(
        screen, info_font, f"Your party recovered {percent}% health",
        GREEN, (500, 405)
      )

    if game.last_revived:
      draw_text(
        screen, info_font,
        f"{', '.join(game.last_revived)} got back up for the boss",
        GREEN, (500, 435)
      )

    if boss_next and game.selected_dungeon in BOSSES:
      boss = BOSSES[game.selected_dungeon]
      draw_text(screen, text_font, f"{boss.name} awaits...", RED, (500, 480))
    else:
      draw_text(
        screen, text_font, "A group of enemies awaits...", WHITE, (500, 480)
      )
    self.back_button(screen, info_font, self._back)
    self.button(screen, info_font, "Begin Encounter", (500, 560), self._begin)

    draw_text(
      screen, info_font, "Enter: Begin Encounter | Escape: Back", GRAY, (500, 630)
    )
