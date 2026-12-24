"""Game rules, one character at a time (unit tests)
FR: Règles du jeu, un personnage à la fois (tests unitaires)"""
import pytest
from app.game import Assassin, Mage, Slayer, Demon


# ---- Assassin
def test_attack_deals_damage(hero):
    """An attack removes twice the attacker's force
    FR: Une attaque retire deux fois la force de l'attaquant"""
    target = Assassin("Mob", hp=50, force=5)
    assert hero.attack(target) == 30
    assert target.hp == 20

def test_dead_assassin_cannot_attack(hero):
    """A dead assassin cannot attack
    FR: Un assassin mort ne peut pas attaquer"""
    hero.hp = 0
    with pytest.raises(ValueError):
        hero.attack(Assassin("Mob"))

def test_hp_never_below_zero(hero):
    """Health never goes below zero
    FR: La vie ne descend jamais sous zéro"""
    hero.take_damage(99999)
    assert hero.hp == 0

def test_dodge_cancels_one_hit(hero):
    """A dodge cancels one hit, not the next one
    FR: Une esquive annule un coup, pas le suivant"""
    hero.dodge()
    assert hero.take_damage(50) == 0
    assert hero.hp == 100
    hero.take_damage(10)
    assert hero.hp == 90

def test_level_up(hero):
    """A new level gives force and full health
    FR: Un nouveau niveau donne de la force et toute la vie"""
    hero.level_up()
    assert hero.level == 2
    assert hero.force == 20
    assert hero.hp == hero.hp_max


# ---- Mage
def test_spell_damage_and_mana():
    """A spell hurts the target and costs mana
    FR: Un sort blesse la cible et coûte du mana"""
    mage, target = Mage("Mage", mana=50), Mage("Mob", hp=40)
    assert mage.cast_spell(target) == 20
    assert target.hp == 20
    assert mage.mana == 40

def test_not_enough_mana():
    """No spell without enough mana
    FR: Pas de sort sans assez de mana"""
    with pytest.raises(ValueError):
        Mage("Mage", mana=5).cast_spell(Mage("Mob"), mana_cost=10)

def test_mana_regen_is_capped():
    """Mana never goes above its maximum
    FR: Le mana ne dépasse jamais son maximum"""
    mage = Mage("Mage", mana=50)
    mage.mana = 45
    mage.regen_mana(20)
    assert mage.mana == 50

@pytest.mark.parametrize("cost,expected", [(5, 45), (10, 40), (50, 0)])
def test_mana_consumption(cost, expected):
    """A spell costs exactly the mana asked
    FR: Un sort coûte exactement le mana demandé"""
    mage = Mage("Mage", mana=50)
    mage.cast_spell(Mage("Mob"), mana_cost=cost)
    assert mage.mana == expected


# ---- Slayer and Demon (exam exercise)
def test_demon_resistance():
    """A demon's resistance reduces the damage
    FR: La résistance d'un démon réduit les dégâts"""
    d = Demon("D", hp=80, resistance=5)
    assert d.take_damage(10) == 5
    assert d.hp == 75
    assert d.take_damage(3) == 0

def test_mark_boosts_and_expires():
    """The mark triples the force, then wears off
    FR: La marque triple la force, puis disparaît"""
    s, d = Slayer("S", force=10), Demon("D", hp=200, resistance=0)
    s.activate_mark(duration=2)
    assert s.force == 30
    assert s.hp_max == 70
    assert s.attack(d) == 60
    with pytest.raises(ValueError):
        s.activate_mark()
    s.next_turn()
    s.next_turn()
    assert not s.mark_active
    assert s.force == 10

def test_dead_slayer_cannot_attack():
    """A dead slayer cannot attack
    FR: Un pourfendeur mort ne peut pas attaquer"""
    with pytest.raises(ValueError):
        Slayer("S", hp=0).attack(Demon("D"))

def test_slayer_takes_damage_never_below_zero():
    """A slayer loses health, never below zero
    FR: Un pourfendeur perd de la vie, jamais sous zéro"""
    s = Slayer("S", hp=100)
    assert s.take_damage(30) == 30
    assert s.hp == 70
    s.take_damage(99999)
    assert s.hp == 0
