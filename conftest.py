from unittest.mock import Mock
import pytest
from praktikum.burger import Burger
from data import BUN_DATA, SAUCE_DATA

@pytest.fixture
def burger():
    return Burger()

@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = BUN_DATA['name']
    bun.get_price.return_value = BUN_DATA['price']
    return bun

@pytest.fixture
def mock_ingredient():
    ingredient = Mock()
    ingredient.get_type.return_value = SAUCE_DATA['type']
    ingredient.get_name.return_value = SAUCE_DATA['name']
    ingredient.get_price.return_value = SAUCE_DATA['price']
    return ingredient
