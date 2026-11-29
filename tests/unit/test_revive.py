import unittest

from hero_data import BRAEKS
import effects_data as fx


class TestRevive(unittest.TestCase):

  def test_brings_a_defeated_hero_back_with_a_clean_slate(self):
    braeks = BRAEKS.clone()
    braeks.add_effect(fx.POISON.clone())
    braeks.take_damage(10_000)

    self.assertTrue(braeks.revive(17))

    self.assertEqual(braeks.health, 17)
    self.assertEqual(braeks.active_effects, [])

  def test_does_nothing_to_a_living_hero(self):
    braeks = BRAEKS.clone()
    braeks.take_damage(30)
    hurt = braeks.health

    self.assertFalse(braeks.revive(50))
    self.assertEqual(braeks.health, hurt)

  def test_never_revives_above_max_or_at_zero(self):
    braeks = BRAEKS.clone()
    braeks.take_damage(10_000)
    braeks.revive(0)
    self.assertEqual(braeks.health, 1)

    braeks.take_damage(10_000)
    braeks.revive(1_000)
    self.assertEqual(braeks.health, braeks.max_health)
