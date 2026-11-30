from dataclasses import dataclass
from typing import Callable

import pygame

from .widgets import BACK_BUTTON_CENTER, button_rect, draw_button


@dataclass
class ClickRegion:
  """Part of the screen the mouse can click (and hover over)."""
  rect: pygame.Rect
  on_click: Callable
  on_hover: Callable | None = None


class Screen:
  """Base interface every screen implements.

  Game just calls handle_input()/draw() on whichever screen matches
  the current GameState — it doesn't need to know what's inside.

  Mouse support is shared here: while drawing, a screen registers each
  clickable thing with add_region(), giving the same action its key runs.
  Clicks and hovers then find the region under the mouse, so the mouse and
  the keyboard always do the same thing.
  """

  def __init__(self):
    self._regions: list[ClickRegion] = []
    self.mouse_pos = None

  def handle_input(self, event, game):
    raise NotImplementedError

  def draw(self, screen, game):
    raise NotImplementedError

  # --- Mouse ------------------------------------------------------------

  def begin_regions(self):
    """Forget last frame's regions; call at the start of draw()."""
    self._regions = []

  def add_region(self, rect, on_click, on_hover=None):
    """Make `rect` clickable. Callbacks receive the game."""
    self._regions.append(ClickRegion(pygame.Rect(rect), on_click, on_hover))

  def region_at(self, pos):
    """The region under `pos` (the last one drawn wins), or None."""
    for region in reversed(self._regions):
      if region.rect.collidepoint(pos):
        return region
    return None

  def button(self, surface, font, label, center, on_click):
    """Draw a clickable button (gold under the mouse) and register it."""
    hovered = self.is_hovered(button_rect(font, label, center))
    rect = draw_button(surface, font, label, center, hovered)
    self.add_region(rect, on_click)
    return rect

  def back_button(self, surface, font, on_click):
    """The Back button, always in the top-left corner."""
    return self.button(surface, font, "Back", BACK_BUTTON_CENTER, on_click)

  def is_hovered(self, rect):
    return self.mouse_pos is not None and pygame.Rect(rect).collidepoint(self.mouse_pos)

  def handle_click(self, pos, game) -> bool:
    """Left click: run the action under the mouse. Returns True if one ran."""
    region = self.region_at(pos)
    if region is None:
      return False

    region.on_click(game)
    return True

  def handle_right_click(self, pos, game) -> bool:
    """Right click; screens that support going back override this."""
    return False

  def handle_hover(self, pos, game):
    self.mouse_pos = pos
    region = self.region_at(pos)

    if region is not None and region.on_hover is not None:
      region.on_hover(game)
