import unittest

from screens.base import Screen


class Dummy(Screen):
  def handle_input(self, event, game):
    pass

  def draw(self, screen, game):
    pass


class TestClickRegions(unittest.TestCase):

  def setUp(self):
    self.screen = Dummy()
    self.clicked = []
    self.hovered = []

  def add(self, name, rect):
    self.screen.add_region(
      rect,
      lambda game: self.clicked.append(name),
      lambda game: self.hovered.append(name),
    )

  def test_a_click_runs_the_region_under_the_mouse(self):
    self.add("a", (0, 0, 100, 50))
    self.add("b", (0, 100, 100, 50))

    self.assertTrue(self.screen.handle_click((50, 120), None))
    self.assertEqual(self.clicked, ["b"])

  def test_a_click_on_empty_space_does_nothing(self):
    self.add("a", (0, 0, 100, 50))

    self.assertFalse(self.screen.handle_click((500, 500), None))
    self.assertEqual(self.clicked, [])

  def test_the_region_drawn_last_wins_where_they_overlap(self):
    self.add("under", (0, 0, 100, 100))
    self.add("over", (25, 25, 50, 50))

    self.screen.handle_click((50, 50), None)

    self.assertEqual(self.clicked, ["over"])

  def test_hover_remembers_the_mouse_and_runs_the_hover_action(self):
    self.add("a", (0, 0, 100, 50))

    self.screen.handle_hover((10, 10), None)

    self.assertEqual(self.hovered, ["a"])
    self.assertTrue(self.screen.is_hovered((0, 0, 100, 50)))
    self.assertFalse(self.screen.is_hovered((200, 200, 10, 10)))

  def test_each_draw_starts_with_no_regions(self):
    self.add("a", (0, 0, 100, 50))

    self.screen.begin_regions()

    self.assertFalse(self.screen.handle_click((10, 10), None))

  def test_right_click_does_nothing_by_default(self):
    self.assertFalse(self.screen.handle_right_click((10, 10), None))
