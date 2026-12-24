import pytest
from app.game import Assassin


@pytest.fixture
def hero():
    return Assassin("Hero", hp=100, force=15)
