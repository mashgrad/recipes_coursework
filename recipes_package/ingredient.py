#!/usr/bin/env python3

"""
Модуль, описывающий ингредиент
"""


class Ingredient:
    """
    Класс ингредиента
    """

    def __init__(self, name, amount, calories_per_100=0.0):
        """
        Конструктор ингредиента.

        :param name: название ингредиента (например, "Яйцо")
        :param amount: количество ингредиента (в граммах)
        :param calories_per_100: калорийность на 100 единиц продукта
        :raises ValueError: если переданы некорректные данные
        """
        if not name or not isinstance(name, str):
            raise ValueError("Название ингредиента должно быть непустой строкой")
        if amount < 0:
            raise ValueError("Количество не может быть отрицательным")
        if calories_per_100 < 0:
            raise ValueError("Калорийность не может быть отрицательной")
        self.name = name.strip()
        self.amount = float(amount)
        self.calories_per_100 = float(calories_per_100)

    @property
    def calories(self):
        """
        Вычисляет калорийность всего количества ингредиента

        :return: общая калорийность (float)
        """
        return self.calories_per_100 * self.amount / 100.0

    def __eq__(self, other):
        """
        Сравнивает два ингредиента по названию (без учета регистра)
        """
        if not isinstance(other, Ingredient):
            return NotImplemented
        return self.name.lower() == other.name.lower()

    def __hash__(self):
        """
        Возвращает хеш на основе названия ингредиента
        """
        return hash(self.name.lower())

    def __str__(self):
        """
        Возвращает строковое представление ингредиента
        """
        return "{}: {} ед. ({} ккал)".format(
            self.name, self.amount, round(self.calories, 2)
        )

    def __repr__(self):
        """
        Возвращает отладочное представление ингредиента
        """
        return "Ingredient('{}', {}, {})".format(
            self.name, self.amount, self.calories_per_100
        )
