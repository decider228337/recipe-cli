"""Фабрики функций для обработки ингредиентов."""

from typing import Callable

IngredientList = list[str]

IngredientOperation = Callable[[IngredientList], IngredientList]


def create_slicer(thickness: float) -> IngredientOperation:
    """Создаёт функцию для нарезки ингредиентов."""
    def slicer(ingredients: IngredientList) -> IngredientList:
        """Добавляет к каждому ингредиенту суффикс с толщиной нарезки."""
        for i in range(len(ingredients)):
            ingredients[i] = ingredients[i] + f'_sliced_{thickness}mm'
        return ingredients

    return slicer


def create_marinator(sauce: str) -> IngredientOperation:
    """Создаёт функцию для маринования ингредиентов."""
    def marinator(ingredients: IngredientList) -> IngredientList:
        """Добавляет к ингредиентам название соуса."""
        for i in range(len(ingredients)):
            ingredients[i] = ingredients[i] + f'_in_{sauce}'
        return ingredients

    return marinator


def create_heater(temperature: int) -> IngredientOperation:
    """Создаёт функцию для нагревания ингредиентов."""
    def heater(ingredients: IngredientList) -> IngredientList:
        """Добавляет к ингредиентам температуру нагрева."""
        for i in range(len(ingredients)):
            ingredients[i] = ingredients[i] + f'_heated_{temperature}C'
        return ingredients

    return heater


def create_pipeline(operations: list[IngredientOperation]) -> IngredientOperation:
    """Создаёт функцию для последовательного выполнения операций."""
    def pipeline(ingredients: IngredientList) -> IngredientList:
        """Применяет операции к ингредиентам."""
        for operation in operations:
            ingredients = operation(ingredients)
        return ingredients

    return pipeline
