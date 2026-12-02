"""Модуль с классом-миксином."""


class MixinCreationProduct:
    """Миксин: при создании объекта печатает класс и параметры создания."""

    def __init__(self, name, description, price, quantity):
        super().__init__(name, description, price, quantity)
        print(repr(self))

    def __repr__(self):
        return (
            f"{self.__class__.__name__}('{self.name}', '{self.description}', "
            f"{self.price}, {self.quantity})"
        )
