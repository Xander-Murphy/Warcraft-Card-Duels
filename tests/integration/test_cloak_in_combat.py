import unittest

import effects_data as fx
from ability_data.hero_abilities import CLOAK_OF_SHADOWS
from characters import Character
from combat import Combat
from hero_data import GENJO


class TestCloakInCombat(unittest.TestCase):

  def test_cloak_stops_poison_and_curses_ticking_that_round(self):
    genjo = GENJO.clone()
    genjo.add_effect(fx.POISON.clone())
    genjo.add_effect(fx.CORRUPTION.clone())
    dummy = Character("Dummy", "Test", 1_000, 0, 0, 1)
    combat = Combat([genjo], [dummy])
    # No hero has Cloak of Shadows right now, so Genjo is given a copy
    cloak = CLOAK_OF_SHADOWS.clone()
    genjo.abilities.append(cloak)

    combat.queue_action(genjo, cloak, [genjo])
    combat.queue_action(dummy, dummy.basic_attack, [genjo])
    log = [result.description for result in combat.resolve_round()]

    self.assertIn("Genjo is cleansed of Poison, Corruption", log)
    self.assertFalse(any("from Poison" in line or "from Corruption" in line for line in log))
