"""Small RPG domain model used as the system under test.

Author: Youssouf SAOULI
"""


class Assassin:
    """Melee fighter: damage = force * 2, can dodge one hit."""

    def __init__(self, name, hp=100, force=15, level=1):
        self.name = name
        self.hp = hp
        self.hp_max = hp
        self.force = force
        self.level = level
        self.dodge_active = False

    def dodge(self):
        self.dodge_active = True

    def level_up(self):
        self.level += 1
        self.force += 5
        self.hp_max += 20
        self.hp = self.hp_max

    def attack(self, target):
        if self.hp <= 0:
            raise ValueError(f"{self.name} is dead and cannot attack")
        damage = self.force * 2
        target.take_damage(damage)
        return damage

    def take_damage(self, amount):
        if self.dodge_active:
            self.dodge_active = False
            return 0
        self.hp = max(0, self.hp - amount)
        return amount


class Mage:
    """Caster: spells cost mana, mana is capped at mana_max."""

    def __init__(self, name, hp=80, mana=50, spell_power=20):
        self.name = name
        self.hp = hp
        self.mana = mana
        self.mana_max = mana
        self.spell_power = spell_power

    def cast_spell(self, target, mana_cost=10):
        # Bug found by the integration test of the original TP, now fixed:
        if self.hp <= 0:
            raise ValueError(f"{self.name} is dead and cannot cast")
        if self.mana < mana_cost:
            raise ValueError(f"{self.name} does not have enough mana")
        self.mana -= mana_cost
        target.take_damage(self.spell_power)
        return self.spell_power

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        return amount

    def regen_mana(self, amount):
        self.mana = min(self.mana_max, self.mana + amount)


class Slayer:
    """Exam exercise: a 'mark' triples force for N turns and lowers max HP."""

    def __init__(self, name, hp=100, force=10):
        self.name = name
        self.hp = hp
        self.hp_max = hp
        self.force = force
        self.mark_active = False
        self.mark_turns_left = 0

    def attack(self, demon):
        if self.hp <= 0:
            raise ValueError(f"{self.name} is dead")
        multiplier = 2 if self.mark_active else 1
        damage = self.force * multiplier
        demon.take_damage(damage)
        return damage

    def activate_mark(self, duration=5):
        if self.mark_active:
            raise ValueError("Mark already active")
        self.mark_active = True
        self.mark_turns_left = duration
        self.force *= 3
        self.hp_max = int(self.hp_max * 0.7)

    def next_turn(self):
        if self.mark_active:
            self.mark_turns_left -= 1
            if self.mark_turns_left <= 0:
                self.mark_active = False
                self.force = self.force // 3

    def take_damage(self, amount):
        self.hp = max(0, self.hp - amount)
        return amount


class Demon:
    def __init__(self, name, hp=80, resistance=5):
        self.name = name
        self.hp = hp
        self.resistance = resistance

    def take_damage(self, amount):
        real = max(0, amount - self.resistance)
        self.hp = max(0, self.hp - real)
        return real

    def is_defeated(self):
        return self.hp <= 0
