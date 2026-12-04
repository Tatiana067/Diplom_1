from unittest.mock import Mock
import pytest


class TestBurger:
    def test_init_bun_is_none(self, burger):
        assert burger.bun is None

    def test_init_ingredients_is_empty_list(self, burger):
        assert burger.ingredients == []

    def test_set_buns_bun_object_sets_bun(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_ingredient_object_adds_to_ingredients(
        self, burger, mock_ingredient
    ):
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients == [mock_ingredient]

    def test_remove_ingredient_valid_index_removes_ingredient(
        self, burger, mock_ingredient
    ):
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient_2)
        burger.remove_ingredient(0)
        assert burger.ingredients == [mock_ingredient_2]

    def test_move_ingredient_valid_indexes_changes_order(
        self, burger, mock_ingredient
    ):
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient_2)
        burger.move_ingredient(0, 1)
        assert burger.ingredients == [mock_ingredient_2, mock_ingredient]

    def test_get_price_only_bun_returns_double_bun_price(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.get_price() == 1900.0

    @pytest.mark.parametrize(
        "bun_price, ingredient_price, expected_price",
        [
            (1255.0, 90.0, 2600.0),   # Краторная булка N-200i + Соус Spicy-X
            (950.0, 424.0, 2324.0),   # Флюоресцентная булка R2-D3 + Биокотлета
        ],
    )
    def test_get_price_bun_and_ingredient_returns_total_price(
        self, burger, mock_bun, mock_ingredient, bun_price, ingredient_price, expected_price
    ):
        mock_bun.get_price.return_value = bun_price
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
        self, burger, mock_bun, mock_ingredient, ingredient_type, ingredient_name, expected_type
    ):
        mock_ingredient.get_type.return_value = ingredient_type
        mock_ingredient.get_name.return_value = ingredient_name
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_receipt = (
            "(==== Флюоресцентная булка R2-D3 ====)\n"
            f"= {expected_type} {ingredient_name} =\n"
            "(==== Флюоресцентная булка R2-D3 ====)\n\n"
            "Price: 1990.0"
        )
        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_multiple_ingredients_returns_formatted_receipt(
        self, burger, mock_bun, mock_ingredient
    ):
        mock_filling = Mock()
        mock_filling.get_type.return_value = "FILLING"
        mock_filling.get_name.return_value = "Биокотлета из марсианской Магнолии"
        mock_filling.get_price.return_value = 424.0

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_filling)

        expected_receipt = (
            "(==== Флюоресцентная булка R2-D3 ====)\n"
            "= sauce Соус Spicy-X =\n"
            "= filling Биокотлета из марсианской Магнолии =\n"
            "(==== Флюоресцентная булка R2-D3 ====)\n\n"
            "Price: 2414.0"
        )
        assert burger.get_receipt() == expected_receipt
