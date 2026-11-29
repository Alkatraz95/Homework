"""Тесты абстрактного базового класса BaseProduct."""

import pytest

from src.base_product import BaseProduct
from src.product import LawnGrass, Product, Smartphone


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct("Товар", "Описание", 100, 1)


def test_product_subclasses_base_product():
    assert issubclass(Product, BaseProduct)
    assert issubclass(Smartphone, BaseProduct)
    assert issubclass(LawnGrass, BaseProduct)


def test_heirs_inherit_only_from_product():
    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


def test_common_functionality_via_base_class(product):
    assert product.price == 50000.0
    assert str(product) == "Смартфон, 50000.0 руб. Остаток: 10 шт."

    other = Product("Ноутбук", "Игровой ноутбук", 90000.0, 5)
    assert product + other == 50000.0 * 10 + 90000.0 * 5


def test_new_product_from_base_class():
    data = {
        "name": "Планшет",
        "description": "Для чтения",
        "price": 30000.0,
        "quantity": 3,
    }
    new_item = Product.new_product(data)
    assert new_item.name == "Планшет"
