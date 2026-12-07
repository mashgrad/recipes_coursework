#!/usr/bin/env python3

"""
Модуль, реализующий книгу рецептов
"""
from .recipe import Recipe


class Cookbook:
    """
    Класс книги рецептов

    :param name: название книги (по умолчанию "Моя кулинарная книга")
    """

    def __init__(self, name="Кулинарная книга"):
        self.name = name
        self._recipes = []

    @property
    def recipes(self):
        """
        Возвращает копию списка рецептов в книге

        :return: список объектов Recipe
        """
        return list(self._recipes)

    def add_recipe(self, recipe):
        """
        Добавляет рецепт в книгу

        :param recipe: объект Recipe
        :raises TypeError: если передан не объект Recipe
        :raises ValueError: если рецепт с таким названием уже есть в книге
        """
        if not isinstance(recipe, Recipe):
            raise TypeError("Ожидается объект Recipe")
        if any(r.title.lower() == recipe.title.lower() for r in self._recipes):
            raise ValueError(
                "Рецепт с названием '{}' уже существует".format(recipe.title)
            )
        self._recipes.append(recipe)
        return recipe

    def remove_recipe(self, title):
        """
        Удаляет рецепт из книги по названию

        :param title: название рецепта
        :return: True, если рецепт удален, иначе False
        """
        if not title:
            return False
        title_lower = title.strip().lower()
        for i, r in enumerate(self._recipes):
            if r.title.lower() == title_lower:
                del self._recipes[i]
                return True
        return False

    def get_recipe(self, title):
        """
        Ищет рецепт в книге по названию

        :param title: название рецепта
        :return: объект Recipe или None, если рецепт не найден
        """
        title_lower = title.strip().lower()
        for r in self._recipes:
            if r.title.lower() == title_lower:
                return r
        return None

    def total_calories(self):
        """
        Считает суммарную калорийность всех рецептов в книге

        :return: общая калорийность (float)
        """
        return sum(r.total_calories() for r in self._recipes)

    def recipe_calories(self, title):
        """
        Считает калорийность конкретного рецепта

        :param title: название рецепта
        :return: калорийность (float)
        :raises KeyError: если рецепт с таким названием не найден
        """
        recipe = self.get_recipe(title)
        if recipe is None:
            raise KeyError("Рецепт '{}' не найден".format(title))
        return recipe.total_calories()

    def shopping_list(self):
        """
        Формирует список покупок по всем рецептам в книге
        Одинаковые ингредиенты из разных рецептов суммируются

        :return: словарь вида {название: {"name": имя, "amount": количество}}
        """
        result = {}
        for recipe in self._recipes:
            for ing in recipe.ingredients:
                key = ing.name.lower()
                if key in result:
                    result[key]["amount"] += ing.amount
                else:
                    result[key] = {"name": ing.name, "amount": ing.amount}
        return result

    def find_recipes_by_ingredients(self, ingredient_names, require_all=True):
        """
        Ищет рецепты по списку ингредиентов

        :param ingredient_names: список названий ингредиентов
        :param require_all: если True — ищет рецепты, содержащие ВСЕ ингредиенты;
                            если False — хотя бы ОДИН из них.
        :return: список найденных объектов Recipe
        """
        if not ingredient_names:
            return []
        names = [n.strip().lower() for n in ingredient_names if n and n.strip()]
        if not names:
            return []

        found = []
        for recipe in self._recipes:
            recipe_names = {ing.name.lower() for ing in recipe.ingredients}
            if require_all:
                if all(n in recipe_names for n in names):
                    found.append(recipe)
            else:
                if any(n in recipe_names for n in names):
                    found.append(recipe)
        return found

    def __len__(self):
        """
        Возвращает количество рецептов в книге
        """
        return len(self._recipes)

    def __iter__(self):
        """
        Позволяет перебирать рецепты в цикле for
        """
        return iter(self._recipes)

    def __str__(self):
        """
        Возвращает строковое представление книги (название и список рецептов)
        """
        lines = [
            "Рецептов: {}".format(len(self._recipes)),
        ]
        for r in self._recipes:
            lines.append("- {}".format(r.title))
        return "\n".join(lines)
