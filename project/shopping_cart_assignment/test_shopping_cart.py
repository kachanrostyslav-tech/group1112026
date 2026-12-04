import pytest

from shopping_cart import ShoppingCart


class TestShoppingCart:
    def setup_method(self) -> None:
        self.cart = ShoppingCart()

    def test_cart_starts_with_empty_items_list(self) -> None:
        assert self.cart.items == []

    def test_add_item_to_empty_cart(self) -> None:
        self.cart.add_item("Apple", 1.50, 3)
        assert self.cart.items == [
            {"name": "Apple", "price": 1.50, "quantity": 3}
        ]

    def test_add_different_items(self) -> None:
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.add_item("Bread", 2.75, 1)
        assert self.cart.items == [
            {"name": "Apple", "price": 1.50, "quantity": 2},
            {"name": "Bread", "price": 2.75, "quantity": 1},
        ]

    def test_adding_existing_item_sums_quantities(self) -> None:
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.add_item("Apple", 1.50, 4)
        assert len(self.cart.items) == 1
        assert self.cart.items[0]["quantity"] == 6

    def test_adding_existing_item_updates_price(self) -> None:
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.add_item("Apple", 1.75, 1)
        assert self.cart.items[0]["price"] == 1.75
        assert self.cart.items[0]["quantity"] == 3

    def test_remove_item_from_cart(self) -> None:
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.add_item("Bread", 2.75, 1)
        self.cart.remove_item("Apple")
        assert self.cart.items == [
            {"name": "Bread", "price": 2.75, "quantity": 1}
        ]

    def test_remove_missing_item_does_nothing(self) -> None:
        self.cart.add_item("Apple", 1.50, 2)
        self.cart.remove_item("Banana")
        assert self.cart.items == [
            {"name": "Apple", "price": 1.50, "quantity": 2}
        ]

    def test_remove_item_from_empty_cart_does_nothing(self) -> None:
        self.cart.remove_item("Apple")
        assert self.cart.items == []
