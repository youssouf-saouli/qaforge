"""Characters fighting each other (integration tests)
FR: Des personnages qui s'affrontent (tests d'intégration)"""
import pytest
from app.game import Mage, Slayer, Demon


def test_fight_assassin_vs_mage(hero):
    """An assassin and a mage hurt each other
    FR: Un assassin et un mage se blessent"""
    mage = Mage("Mob mage", hp=50, mana=30)
    d1 = hero.attack(mage)
    assert mage.hp == 50 - d1
    d2 = mage.cast_spell(hero)
    assert hero.hp == 100 - d2
    assert mage.mana == 20

def test_dead_mage_cannot_cast(hero):
    """A dead mage cannot cast a spell (an old bug, kept under watch)
    FR: Un mage mort ne peut pas lancer de sort (ancien bug, gardé sous surveillance)"""
    hero.force = 50
    mage = Mage("Weak", hp=30)
    hero.attack(mage)
    assert mage.hp == 0
    with pytest.raises(ValueError):
        mage.cast_spell(hero)

def test_demon_defeated():
    """A demon with no health left is defeated
    FR: Un démon sans vie est vaincu"""
    s, d = Slayer("S", force=100), Demon("D", hp=50)
    s.attack(d)
    assert d.is_defeated()
