from effects import StatusEffect
from lib.types import EffectType, EffectCategory, SpellSchool, Stat

'''
Status effect prototypes. Like hero/enemy/ability data, these are never applied
directly: ApplyStatusEffect clones them onto the target.

StatusEffect(name, type, category, magnitude, duration, schools, stat)
'''

POISON = StatusEffect(
  "Poison",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.POISON,
  10,
  3,
  damage_school=SpellSchool.NATURE
)

ARMOR_BREAK = StatusEffect(
  "Armor Break",
  EffectType.DEBUFF,
  EffectCategory.PHYSICAL,
  5,
  2,
  stat=Stat.DEFENSE
)

ARCANE_VULNERABILITY = StatusEffect(
  "Arcane Vulnerability",
  EffectType.DEBUFF,
  EffectCategory.MAGICAL,
  25,
  3,
  [SpellSchool.ARCANE],
  Stat.RESISTANCE
)

PHYSICAL_IMMUNITY = StatusEffect(
  "Physical Immunity",
  EffectType.IMMUNITY,
  EffectCategory.PHYSICAL,
  0,
  1,
  [SpellSchool.PHYSICAL]
)

MAGICAL_IMMUNITY = StatusEffect(
  "Magical Immunity",
  EffectType.IMMUNITY,
  EffectCategory.MAGICAL,
  0,
  1,
  [
    SpellSchool.ARCANE,
    SpellSchool.FIRE,
    SpellSchool.FROST,
    SpellSchool.HOLY,
    SpellSchool.NATURE,
    SpellSchool.SHADOW
  ]
)

BERSERKER_RAGE = StatusEffect(
  "Berserker Rage",
  EffectType.BUFF,
  EffectCategory.PHYSICAL,
  10,
  3,
  stat=Stat.ATTACK
)

# Durations for the two buffs below are placeholders until balancing (week 14).
ARCANE_BARRIER = StatusEffect(
  "Arcane Barrier",
  EffectType.BUFF,
  EffectCategory.MAGICAL,
  15,
  2,
  list(SpellSchool),
  Stat.RESISTANCE
)

SURVIVAL_INSTINCTS = StatusEffect(
  "Survival Instincts",
  EffectType.BUFF,
  EffectCategory.PHYSICAL,
  7,
  2,
  stat=Stat.DEFENSE
)


# --- Week 11 heroes ----------------------------------------------------------

CORRUPTION = StatusEffect(
  "Corruption",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.CURSE,
  14,
  4,
  damage_school=SpellSchool.SHADOW
)

CURSE_OF_WEAKNESS = StatusEffect(
  "Curse of Weakness",
  EffectType.DEBUFF,
  EffectCategory.CURSE,
  10,
  3,
  stat=Stat.ATTACK
)

FLAME_SHOCK = StatusEffect(
  "Flame Shock",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.MAGICAL,
  6,
  3,
  damage_school=SpellSchool.FIRE
)

CONSECRATION = StatusEffect(
  "Consecration",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.MAGICAL,
  5,
  2,
  damage_school=SpellSchool.HOLY
)

DEVOTION_AURA = StatusEffect(
  "Devotion Aura",
  EffectType.BUFF,
  EffectCategory.MAGICAL,
  4,
  2,
  stat=Stat.DEFENSE
)

BLEED = StatusEffect(
  "Bleed",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.PHYSICAL,
  7,
  3,
  damage_school=SpellSchool.PHYSICAL
)


# --- Enemy abilities (week 12) ------------------------------------------------

BURN = StatusEffect(
  "Burn",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.MAGICAL,
  4,
  3,
  damage_school=SpellSchool.FIRE
)

AGONY = StatusEffect(
  "Agony",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.CURSE,
  5,
  4,
  damage_school=SpellSchool.SHADOW
)

MOONFIRE = StatusEffect(
  "Moonfire",
  EffectType.DAMAGE_OVER_TIME,
  EffectCategory.MAGICAL,
  4,
  3,
  damage_school=SpellSchool.ARCANE
)

CHILLED = StatusEffect(
  "Chilled",
  EffectType.DEBUFF,
  EffectCategory.MAGICAL,
  3,
  2,
  stat=Stat.SPEED
)

ENTANGLED = StatusEffect(
  "Entangled",
  EffectType.DEBUFF,
  EffectCategory.MAGICAL,
  3,
  2,
  stat=Stat.SPEED
)

WEAKENED = StatusEffect(
  "Weakened",
  EffectType.DEBUFF,
  EffectCategory.MAGICAL,
  6,
  2,
  stat=Stat.ATTACK
)

HAMSTRUNG = StatusEffect(
  "Hamstrung",
  EffectType.DEBUFF,
  EffectCategory.PHYSICAL,
  3,
  2,
  stat=Stat.SPEED
)


# Given to a hero revived before the boss: less damage from everything for
# their first round back, so they aren't knocked straight down again
SECOND_WIND = StatusEffect(
  "Second Wind",
  EffectType.BUFF,
  EffectCategory.MAGICAL,
  30,
  1,
  list(SpellSchool),
  Stat.RESISTANCE
)
