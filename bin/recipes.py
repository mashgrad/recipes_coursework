#!/usr/bin/env python3

"""
Главный скрипт курсовой работы
Интерактивный интерфейс для работы с книгой рецептов
Запуск: python -m bin.recipes
"""
import ctypes
from recipes_package.cookbook import Cookbook
from recipes_package.recipe import Recipe
from recipes_package.ingredient import Ingredient

# Принудительно включаем кодировку UTF-8 в консоли Windows
if hasattr(ctypes, 'windll'):
    ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    ctypes.windll.kernel32.SetConsoleCP(65001)


def print_menu():
    print("Книга рецептов")
    print("1. Добавить рецепт")
    print("2. Удалить рецепт")
    print("3. Добавить ингредиент в рецепт")
    print("4. Удалить ингредиент из рецепта")
    print("5. Посчитать калории рецепта")
    print("6. Посчитать калории всей книги")
    print("7. Сформировать список покупок")
    print("8. Найти рецепты по ингредиентам")
    print("9. Показать все рецепты")
    print("0. Выход")


if __name__ == "__main__":
    book = Cookbook("Книга с рецептами")

    while True:
        print_menu()
        choice = input("Выберите действие (0-9): ").strip()

        if choice == "0":
            print("Выход из программы. Пока пока!")
            break

        elif choice == "1":
            title = input("Введите название рецепта: ").strip()
            try:
                description = input("Введите описание (Enter - пропустить): ").strip()
            except EOFError:
                description = ""

            try:
                recipe = Recipe(title, description)
                book.add_recipe(recipe)
                print(f"Рецепт '{title}' успешно добавлен!")
            except Exception as e:
                print(f"!!! ОШИБКА: {type(e).__name__} - {e}")

        elif choice == "2":
            title = input("Введите название рецепта для удаления: ").strip()
            if book.remove_recipe(title):
                print(f"Рецепт '{title}' удален.")
            else:
                print(f"Рецепт '{title}' не найден.")

        elif choice == "3":
            title = input("Введите название рецепта: ").strip()
            recipe = book.get_recipe(title)
            if recipe is None:
                print(f"Рецепт '{title}' не найден.")
                input("\nНажмите Enter, чтобы продолжить")
                continue

            name = input("Введите название ингредиента: ").strip()
            try:
                amount = float(input("Введите количество (в граммах): "))
                calories = float(input("Введите калорийность на 100 г: "))
                ingredient = Ingredient(name, amount, calories)
                recipe.add_ingredient(ingredient)
                print(f"Ингредиент '{name}' добавлен в рецепт '{title}'.")
            except ValueError as e:
                print(f"Ошибка: {e}")

        elif choice == "4":
            title = input("Введите название рецепта: ").strip()
            recipe = book.get_recipe(title)
            if recipe is None:
                print(f"Рецепт '{title}' не найден.")
                input("\nНажмите Enter, чтобы продолжить")
                continue

            name = input("Введите название ингредиента для удаления: ").strip()
            if recipe.remove_ingredient(name):
                print(f"Ингредиент '{name}' удален из рецепта '{title}'.")
            else:
                print(f"Ингредиент '{name}' не найден в рецепте.")

        elif choice == "5":
            title = input("Введите название рецепта: ").strip()
            try:
                cal = book.recipe_calories(title)
                print(f"Калорийность рецепта '{title}': {round(cal, 2)} ккал.")
            except KeyError as e:
                print(f"Ошибка: {e}")

        elif choice == "6":
            total = book.total_calories()
            print(f"Общая калорийность всей книги: {round(total, 2)} ккал.")

        elif choice == "7":
            shopping = book.shopping_list()
            if not shopping:
                print("Список покупок пуст (нет рецептов или ингредиентов).")
            else:
                print("\nСПИСОК ПОКУПОК:")
                for key in sorted(shopping):
                    print(f"  - {shopping[key]['name']}: {shopping[key]['amount']} ед.")

        elif choice == "8":
            ingredients_str = input("Введите ингредиенты через запятую: ").strip()
            if not ingredients_str:
                print("Вы не ввели ни одного ингредиента.")
                input("\nНажмите Enter, чтобы продолжить")
                continue

            ingredients_list = [x.strip() for x in ingredients_str.split(",") if x.strip()]

            mode = input("Искать рецепты, содержащие все ингредиенты (1) или любой из них (2)? [1/2]: ").strip()
            require_all = (mode != "2")

            found = book.find_recipes_by_ingredients(ingredients_list, require_all=require_all)
            if not found:
                print("Рецепты не найдены.")
            else:
                print("\nНайденные рецепты:")
                for r in found:
                    print(f"  - {r.title} (калорийность: {round(r.total_calories(), 2)} ккал)")

        elif choice == "9":
            all_recipes = book.recipes
            if len(all_recipes) == 0:
                print("В книге пока нет рецептов.")
            else:
                print("\nВсе рецепты в книге:")
                for r in all_recipes:
                    print(r)

        else:
            print("Неверный выбор. Пожалуйста, введите число от 0 до 9.")

        if choice != "0":
            input("\nНажмите Enter, чтобы вернуться в меню")