"""Unit tests for the RPG model (fixtures, parametrize, exceptions)."""
import pytest
from app.game import Assassin, Mage, Slayer, Demon


# ---- Assassin unit tests
def test_attack_deals_damage(hero):
    target = Assassin("Mob", hp=50, force=5)
    assert hero.attack(target) == 30
    assert target.hp == 20

def test_dead_assassin_cannot_attack(hero):
    hero.hp = 0
    with pytest.raises(ValueError):
        hero.attack(Assassin("Mob"))

def test_hp_never_below_zero(hero):
    hero.take_damage(99999)
    assert hero.hp == 0

def test_dodge_cancels_one_hit(hero):
    hero.dodge()
    assert hero.take_damage(50) == 0
    assert hero.hp == 100
    hero.take_damage(10)
    assert hero.hp == 90

def test_level_up(hero):
    hero.level_up()
    assert (hero.level, hero.force, hero.hp) == (2, 20, hero.hp_max)


# ---- Mage unit tests
def test_spell_damage_and_mana():
    mage, target = Mage("Mage", mana=50), Mage("Mob", hp=40)
    assert mage.cast_spell(target) == 20
    assert target.hp == 20 and mage.mana == 40

def test_not_enough_mana():
    with pytest.raises(ValueError):
        Mage("Mage", mana=5).cast_spell(Mage("Mob"), mana_cost=10)

def test_mana_regen_is_capped():
    mage = Mage("Mage", mana=50)
    mage.mana = 45
    mage.regen_mana(20)
    assert mage.mana == 50

@pytest.mark.parametrize("cost,expected", [(5, 45), (10, 40), (50, 0)])
def test_mana_consumption(cost, expected):
    mage = Mage("Mage", mana=50)
    mage.cast_spell(Mage("Mob"), mana_cost=cost)
    assert mage.mana == expected


# ---- Exam exercise: Slayer / Demon
def test_demon_resistance():
    d = Demon("D", hp=80, resistance=5)
    assert d.take_damage(10) == 5 and d.hp == 75
    assert d.take_damage(3) == 0

def test_mark_boosts_and_expires():
    s, d = Slayer("S", force=10), Demon("D", hp=200, resistance=0)
    s.activate_mark(duration=2)
    assert s.force == 30 and s.hp_max == 70
    assert s.attack(d) == 60
    with pytest.raises(ValueError):
        s.activate_mark()
    s.next_turn(); s.next_turn()
    assert not s.mark_active and s.force == 10

def test_dead_slayer_cannot_attack():
    with pytest.raises(ValueError):
        Slayer("S", hp=0).attack(Demon("D"))

def test_slayer_takes_damage_never_below_zero():
    s = Slayer("S", hp=100)
    assert s.take_damage(30) == 30
    assert s.hp == 70
    s.take_damage(99999)
    assert s.hp == 0
