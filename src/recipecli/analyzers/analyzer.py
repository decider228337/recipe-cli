"""Класс для анализа и обработки рецептов."""

from ..factories.transformers import IngredientOperation


class Recipe:
    """Хранит ингредиенты рецепта и историю их обработки."""

    def __init__(self, ingredients: list[str]) -> None:
        """Создаёт рецепт с начальным списком ингредиентов."""
        self._ingredients: list[str] = list(ingredients)
        self._history: list[str] = []

    def __call__(self, operation: IngredientOperation) -> None:
        """Применяет операцию к ингредиентам и записывает её в историю."""
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)

    def __len__(self) -> int:
        """Возвращает количество ингредиентов."""
        return len(self._ingredients)

    def __str__(self) -> str:
        """Возвращает строковое представление первых трёх ингредиентов."""
        return f"Recipe: {self._ingredients[:3]}"

    def history(self) -> list[str]:
        """Возвращает копию истории применённых операций."""
        return self._history.copy()

    def get_ingredients(self) -> list[str]:
        """Возвращает копию текущего списка ингредиентов."""
        return self._ingredients.copy()