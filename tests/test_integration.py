"""Integration tests: characters fighting each other."""
import pytest
from app.game import Mage, Slayer, Demon


def test_fight_assassin_vs_mage(hero):
    mage = Mage("Mob mage", hp=50, mana=30)
    d1 = hero.attack(mage)
    assert mage.hp == 50 - d1
    d2 = mage.cast_spell(hero)
    assert hero.hp == 100 - d2 and mage.mana == 20

def test_dead_mage_cannot_cast(hero):
    """Regression test for the bug revealed by integration testing."""
    hero.force = 50
    mage = Mage("Weak", hp=30)
    hero.attack(mage)
    assert mage.hp == 0
    with pytest.raises(ValueError):
        mage.cast_spell(hero)

def test_demon_defeated():
    s, d = Slayer("S", force=100), Demon("D", hp=50)
    s.attack(d)
    assert d.is_defeated()
