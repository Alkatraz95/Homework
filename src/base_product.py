"""Модуль с абстрактным базовым классом товара."""

from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """Абстрактный базовый класс товара с общей функциональностью."""

    name: str
    description: str
    quantity: int

    @abstractmethod
    def __init__(self, name, description, price, quantity):
        """Инициализирует общие для всех товаров атрибуты."""
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.quantity = quantity
        self.__price = price

    @property
    def price(self):
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price):
        """Устанавливает новую цену, если она положительная."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    def __str__(self):
        """Строковое представление товара для пользователя."""
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        """Возвращает полную стоимость товаров на складе двух объектов."""
        if type(self) is not type(other):
            raise TypeError(
                "Складывать можно только товары из одинаковых классов продуктов"
            )
        return self.__price * self.quantity + other.__price * other.quantity

    @classmethod
    def new_product(cls, product_data):
        """Создаёт товар из словаря с параметрами."""
        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"],
        )
