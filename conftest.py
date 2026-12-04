from unittest.mock import Mock
import pytest
from praktikum.burger import Burger


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "Флюоресцентная булка R2-D3"
    bun.get_price.return_value = 950.0
    return bun


@pytest.fixture
def mock_ingredient():
    ingredient = Mock()
    ingredient.get_type.return_value = "SAUCE"
    ingredient.get_name.return_value = "Соус Spicy-X"
    ingredient.get_price.return_value = 90.0
    return ingredient
