import pytest
from unittest.mock import Mock
from praktikum.burger import Burger


class TestBurger:
    def test_init_bun_is_none(self):
        burger = Burger()
        assert burger.bun is None

    def test_init_ingredients_is_empty_list(self):
        burger = Burger()
        assert burger.ingredients == []

    def test_set_buns_bun_object_sets_bun(self):
        burger = Burger()
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_ingredient_object_adds_to_ingredients(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_valid_index_removes_ingredient(self):
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        burger.remove_ingredient(0)

        assert burger.ingredients == [mock_ingredient_2]

    def test_move_ingredient_valid_indexes_changes_order(self):
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)

        burger.move_ingredient(0, 1)

        assert burger.ingredients == [mock_ingredient_2, mock_ingredient_1]

    @pytest.mark.parametrize(
        "bun_price, ingredient_price, expected_price",
        [
            (1255.0, 90.0, 2600.0),  # Краторная булка N-200i + Соус Spicy-X
            (988.0, 424.0, 2400.0),  # Флюоресцентная булка R2-D3 + Биокотлета
            (1255.0, 0.0, 2510.0),  # Только булка
        ],
    )
    def test_get_price_bun_and_ingredient_returns_total_price(
        self, bun_price, ingredient_price, expected_price
    ):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = ingredient_price

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        assert burger.get_price() == expected_price

    @pytest.mark.parametrize(
        "ingredient_type, ingredient_name, expected_type",
        [
            ("SAUCE", "Соус Spicy-X", "sauce"),
            ("FILLING", "Биокотлета из марсианской Магнолии", "filling"),
        ],
    )
    def test_get_receipt_bun_and_ingredient_returns_formatted_receipt(
        self, ingredient_type, ingredient_name, expected_type
    ):
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_name.return_value = "Флюоресцентная булка R2-D3"
        mock_bun.get_price.return_value = 988.0

        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = ingredient_type
        mock_ingredient.get_name.return_value = ingredient_name
        mock_ingredient.get_price.return_value = 90.0

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        expected_receipt = (
            "(==== Флюоресцентная булка R2-D3 ====)\n"
            f"= {expected_type} {ingredient_name} =\n"
            "(==== Флюоресцентная булка R2-D3 ====)\n\n"
            "Price: 2066.0"
        )

        assert burger.get_receipt() == expected_receipt
