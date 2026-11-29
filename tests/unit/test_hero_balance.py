import unittest

from characters import Character
from hero_data import GENJO, LIORA, VESK


def dummy():
  return Character("Dummy", "Test", 1_000, 0, 0, 1)


def ability_of(hero, name):
  return next(a for a in hero.abilities if a.name == name)


class TestGenjo(unittest.TestCase):

  def test_traded_cloak_of_shadows_for_eviscerate(self):
    names = [ability.name for ability in GENJO.abilities]

    self.assertIn("Eviscerate", names)
    self.assertNotIn("Cloak of Shadows", names)
    self.assertIn("Evasion", names)  # he keeps one immunity

  def test_eviscerate_is_his_hardest_hit(self):
    genjo, target = GENJO.clone(), dummy()

    ability_of(genjo, "Eviscerate").apply(genjo, [target])

    self.assertEqual(target.max_health - target.health, round(36 * 1.23))
    self.assertEqual(
      max(a.power for a in GENJO.abilities), ability_of(GENJO, "Eviscerate").power
    )


class TestVesk(unittest.TestCase):

  def test_shadow_bolt_hits_harder(self):
    vesk, target = VESK.clone(), dummy()

    ability_of(vesk, "Shadow Bolt").apply(vesk, [target])

    self.assertEqual(target.max_health - target.health, round(30 * 1.24))

  def test_corruption_ticks_for_fourteen(self):
    target = dummy()
    ability_of(VESK, "Corruption").apply(VESK.clone(), [target])

    self.assertEqual([r.amount for r in target.end_round()], [14])


class TestLiora(unittest.TestCase):

  def test_flash_heal_cannot_be_cast_two_rounds_running(self):
    liora = LIORA.clone()
    flash_heal = ability_of(liora, "Flash Heal")

    flash_heal.use()
    liora.end_round()

    self.assertFalse(liora.can_use(flash_heal))
    liora.end_round()
    self.assertTrue(liora.can_use(flash_heal))
