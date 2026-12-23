import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

import pytest
from app.game import Assassin


@pytest.fixture
def hero():
    return Assassin("Hero", hp=100, force=15)
