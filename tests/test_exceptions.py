"""Тесты обработки исключений и среднего ценника категории."""

import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def test_product_zero_quantity_raises():
    with pytest.raises(
        ValueError, match="Товар с нулевым количеством не может быть добавлен"
    ):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)


def test_smartphone_zero_quantity_raises():
    with pytest.raises(ValueError):
        Smartphone("Samsung", "Флагман", 180000.0, 0, 95.5, "S23 Ultra", 256, "Серый")


def test_lawngrass_zero_quantity_raises():
    with pytest.raises(ValueError):
        LawnGrass("Трава", "Газонная", 500.0, 0, "Россия", "7 дней", "Зелёный")


def test_mixin_silent_on_invalid_product(capsys):
    with pytest.raises(ValueError):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)

    captured = capsys.readouterr()
    assert captured.out == ""


def test_middle_price_single_product(category):
    assert category.middle_price() == 50000.0


def test_middle_price_multiple_products():
    p1 = Product("Товар A", "Описание A", 100.0, 10)
    p2 = Product("Товар B", "Описание B", 300.0, 5)
    category = Category("Тест", "Описание", [p1, p2])

    assert category.middle_price() == 200.0


def test_middle_price_empty_category_returns_zero():
    category = Category("Пустая категория", "Категория без продуктов", [])

    assert category.middle_price() == 0
