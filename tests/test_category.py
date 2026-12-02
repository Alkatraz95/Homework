"""Тесты класса Category и счётчиков."""

from src.category import Category
from src.product import Product


def test_category_init(category, product):
    assert category.name == "Электроника"
    assert category.description == "Техника и гаджеты"


def test_products_getter_returns_list(category, product):
    assert category.products == [product]
    assert len(category.products) == 1


def test_products_getter_returns_copy(category, product):
    items = category.products
    items.append("мусор")
    assert len(category.products) == 1


def test_category_counters(category, product):
    Category.category_count = 0
    Category.product_count = 0

    another = Product("Ноутбук", "Игровой ноутбук", 90000.0, 5)
    Category("Ноутбуки", "Мобильная техника", [another])

    assert Category.category_count == 1
    assert Category.product_count == 1


def test_add_product_increases_count(category):
    Category.product_count = 0

    new_item = Product("Планшет", "Планшет для чтения", 30000.0, 3)
    category.add_product(new_item)

    assert Category.product_count == 1
    assert new_item in category.products
