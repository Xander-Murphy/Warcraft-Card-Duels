"""Small drawing helpers shared by several screens."""
import pygame

from lib.colors import WHITE, GOLD, GRAY

BUTTON_PADDING = (24, 12)
BACK_BUTTON_CENTER = (60, 35)  # every screen's Back button sits top left


def draw_text(screen, font, text, color, center):
  """Draw centred text and return the rectangle it covers."""
  rendered = font.render(text, True, color)
  rect = rendered.get_rect(center=center)
  screen.blit(rendered, rect)
  return rect


def button_rect(font, label, center):
  """Where a button with this label would be drawn."""
  width, height = font.size(label)
  rect = pygame.Rect(0, 0, width + BUTTON_PADDING[0], height + BUTTON_PADDING[1])
  rect.center = center
  return rect


def draw_button(screen, font, label, center, hovered=False):
  """A boxed label, gold while hovered. Returns its rectangle."""
  color = GOLD if hovered else WHITE
  box = button_rect(font, label, center)

  pygame.draw.rect(screen, color, box, width=2, border_radius=6)
  draw_text(screen, font, label, color, center)
  return box


def status_line(character):
  """'Koryne - HP 60/75', or 'Koryne - Defeated' once they are down."""
  if not character.is_alive():
    return f"{character.name} - Defeated"

  return f"{character.name} - HP {character.health}/{character.max_health}"


def draw_status_lines(screen, font, characters, top, spacing, x=500):
  """One centred status line per character, defeated ones greyed out."""
  for index, character in enumerate(characters):
    color = WHITE if character.is_alive() else GRAY
    draw_text(
      screen, font, status_line(character), color, (x, top + index * spacing)
    )
