#!/usr/bin/env python3

"""
Тесты для курсовой работы
Запуск: python -m tests.test_recipes
"""
import unittest

from recipes_package.ingredient import Ingredient
from recipes_package.recipe import Recipe
from recipes_package.cookbook import Cookbook


class TestIngredient(unittest.TestCase):
    """
    Тесты для класса Ingredient
    """

    def test_calories(self):
        """
        Проверяет расчет калорийности
        """
        ing = Ingredient("Сахар", 200, 400)
        self.assertEqual(ing.calories, 800.0)

    def test_negative_amount(self):
        """
        Проверяет, что при отрицательном количестве выбрасывается ошибка
        """
        with self.assertRaises(ValueError):
            Ingredient("Сахар", -100, 400)


class TestRecipe(unittest.TestCase):
    """
    Тесты для класса Recipe
    """

    def setUp(self):
        """
        Подготавливает рецепт для тестов
        """
        self.recipe = Recipe("Бутерброд", "Намазать масло на хлеб.")
        self.recipe.add_ingredient(Ingredient("Хлеб", 50, 250))
        self.recipe.add_ingredient(Ingredient("Масло", 10, 900))

    def test_total_calories(self):
        """
        Проверяет суммарную калорийность рецепта
        """
        self.assertEqual(self.recipe.total_calories(), 215.0)

    def test_add_duplicate_ingredient(self):
        """
        Проверяет, что при добавлении дубликата ингредиента его количество суммируется
        """
        self.recipe.add_ingredient(Ingredient("Хлеб", 20, 250))
        self.assertEqual(len(self.recipe.ingredients), 2)
        bread = [i for i in self.recipe.ingredients if i.name == "Хлеб"][0]
        self.assertEqual(bread.amount, 70.0)

    def test_remove_ingredient(self):
        """
        Проверяет удаление ингредиента
        """
        self.assertTrue(self.recipe.remove_ingredient("Масло"))
        self.assertFalse(self.recipe.remove_ingredient("Сыр"))
        self.assertEqual(len(self.recipe.ingredients), 1)


class TestCookbook(unittest.TestCase):
    """
    Тесты для класса Cookbook
    """

    def setUp(self):
        """
        Подготавливает книгу с двумя рецептами
        """
        self.book = Cookbook("Тестовая книга")
        r1 = Recipe("Омлет")
        r1.add_ingredient(Ingredient("Яйцо", 100, 150))
        r1.add_ingredient(Ingredient("Масло", 10, 900))

        r2 = Recipe("Салат")
        r2.add_ingredient(Ingredient("Помидор", 100, 20))
        r2.add_ingredient(Ingredient("Масло", 5, 900))

        self.book.add_recipe(r1)
        self.book.add_recipe(r2)

    def test_add_duplicate_recipe(self):
        """
        Проверяет, что при добавлении рецепта с существующим названием выбрасывается ошибка
        """
        with self.assertRaises(ValueError):
            self.book.add_recipe(Recipe("Омлет"))

    def test_shopping_list(self):
        """
        Проверяет формирование списка покупок (суммирование одинаковых ингредиентов)
        """
        sl = self.book.shopping_list()
        self.assertEqual(sl["масло"]["amount"], 15.0)
        self.assertEqual(sl["яйцо"]["amount"], 100.0)
        self.assertEqual(len(sl), 3)

    def test_find_all(self):
        """
        Проверяет поиск рецептов, содержащих ВСЕ указанные ингредиенты
        """
        res = self.book.find_recipes_by_ingredients(
            ["Масло", "Яйцо"], require_all=True
        )
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0].title, "Омлет")

    def test_find_any(self):
        """
        Проверяет поиск рецептов, содержащих ХОТЯ БЫ ОДИН из указанных ингредиентов
        """
        res = self.book.find_recipes_by_ingredients(
            ["Яйцо", "Помидор"], require_all=False
        )
        self.assertEqual(len(res), 2)


if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(__import__(__name__))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    if result.wasSuccessful():
        print("\nВсе тесты пройдены успешно!")
    else:
        print("\nНекоторые тесты завершились с ошибкой.")
