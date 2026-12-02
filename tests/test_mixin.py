"""Тесты миксина печати создания объекта."""

from src.product import LawnGrass, Product, Smartphone


def test_mixin_prints_on_product_creation(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)

    captured = capsys.readouterr()
    assert captured.out == "Product('Продукт1', 'Описание продукта', 1200, 10)\n"


def test_mixin_prints_on_smartphone_creation(capsys):
    Smartphone("Samsung", "Флагман", 180000.0, 5, 95.5, "S23 Ultra", 256, "Серый")

    captured = capsys.readouterr()
    assert captured.out == "Smartphone('Samsung', 'Флагман', 180000.0, 5)\n"


def test_mixin_prints_on_lawngrass_creation(capsys):
    LawnGrass("Трава", "Газонная", 500.0, 20, "Россия", "7 дней", "Зелёный")

    captured = capsys.readouterr()
    assert captured.out == "LawnGrass('Трава', 'Газонная', 500.0, 20)\n"


def test_repr_of_created_object(product):
    assert repr(product) == "Product('Смартфон', 'Современный смартфон', 50000.0, 10)"
