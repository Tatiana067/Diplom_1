from unittest.mock import Mock
import pytest
from data import SAUCE_DATA, FILLING_DATA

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
        assert burger.get_price() == mock_bun.get_price() * 2

    @pytest.mark.parametrize(
        'bun_price, ingredient_price, expected_price',
        [
            (1255.0, 90.0, 2600.0),
            (950.0, 424.0, 2324.0),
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
        'ingredient_type, ingredient_name, expected_type',
        [
            (SAUCE_DATA['type'], SAUCE_DATA['name'], SAUCE_DATA['type'].lower()),
            (FILLING_DATA['type'], FILLING_DATA['name'], FILLING_DATA['type'].lower()),
        ],
    )
    def test_get_receipt_bun_and_ingredient_returns_formatted_receipt(
        self, burger, mock_bun, mock_ingredient, ingredient_type, ingredient_name, expected_type
    ):
        mock_ingredient.get_type.return_value = ingredient_type
        mock_ingredient.get_name.return_value = ingredient_name
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        bun_name = mock_bun.get_name()
        expected_price = mock_bun.get_price() * 2 + mock_ingredient.get_price()
        expected_receipt = (
            f'(==== {bun_name} ====)\n'
            f'= {expected_type} {ingredient_name} =\n'
            f'(==== {bun_name} ====)\n\n'
            f'Price: {expected_price}'
        )
        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_multiple_ingredients_returns_formatted_receipt(
        self, burger, mock_bun, mock_ingredient
    ):
        mock_filling = Mock()
        mock_filling.get_type.return_value = FILLING_DATA['type']
        mock_filling.get_name.return_value = FILLING_DATA['name']
        mock_filling.get_price.return_value = FILLING_DATA['price']

        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_filling)

        bun_name = mock_bun.get_name()
        expected_price = (
            mock_bun.get_price() * 2
            + mock_ingredient.get_price()
            + mock_filling.get_price()
        )
        expected_receipt = (
            f'(==== {bun_name} ====)\n'
            f'= {mock_ingredient.get_type().lower()} {mock_ingredient.get_name()} =\n'
            f'= {mock_filling.get_type().lower()} {mock_filling.get_name()} =\n'
            f'(==== {bun_name} ====)\n\n'
            f'Price: {expected_price}'
        )
        assert burger.get_receipt() == expected_receipt
