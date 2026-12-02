"""Модуль с классом Product и его наследниками."""

from src.base_product import BaseProduct
from src.mixins import MixinCreationProduct


class Product(MixinCreationProduct, BaseProduct):
    """Класс товара магазина: миксин печати создания плюс абстрактный товар."""


class Smartphone(Product):
    """Класс смартфона: товар с производительностью, моделью, памятью и цветом."""

    def __init__(self, name, description, price, quantity,
                 efficiency, model, memory, color):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Класс газонной травы: товар со страной-производителем и сроком прорастания."""

    def __init__(self, name, description, price, quantity,
                 country, germination_period, color):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
