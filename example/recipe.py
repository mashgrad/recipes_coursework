#!/usr/bin/env python3

"""
Модуль, описывающий рецепт
"""
from .ingredient import Ingredient

class Recipe:
    def __init__(self, title, description=""):
        if not title or not isinstance(title, str):
            raise ValueError("Название рецепта должно быть непустой строкой")
        self.title = title.strip()
        self.description = description
        self._ingredients = []

    @property
    def ingredients(self):
        return list(self._ingredients)

    def add_ingredient(self, ingredient):
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Ожидается объект Ingredient")
        for existing in self._ingredients:
            if existing.name.lower() == ingredient.name.lower():
                existing.amount += ingredient.amount
                return
        self._ingredients.append(ingredient)

    def remove_ingredient(self, name):
        if not name:
            return False
        name_lower = name.strip().lower()
        for i, ing in enumerate(self._ingredients):
            if ing.name.lower() == name_lower:
                del self._ingredients[i]
                return True
        return False

    def total_calories(self):
        return sum(ing.calories for ing in self._ingredients)

    def has_ingredient(self, name):
        name_lower = name.strip().lower()
        return any(ing.name.lower() == name_lower for ing in self._ingredients)

    def __str__(self):
        lines = ["Рецепт: {}".format(self.title)]
        if self.description:
            lines.append("Описание: {}".format(self.description))
        lines.append("Ингредиенты:")
        if not self._ingredients:
            lines.append("  (нет)")
        else:
            for ing in self._ingredients:
                lines.append("  - {}".format(ing))
        lines.append("Итого калорий: {}".format(round(self.total_calories(), 2)))
        return "\n".join(lines)
