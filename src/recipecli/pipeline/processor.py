"""Класс для обработки ингредиентов."""

from typing import Iterator

from ..factories.transformers import IngredientOperation


class CookingPipeline:
    """Хранит операции и применяет их к ингредиентам."""

    def __init__(self, operations: list[IngredientOperation]) -> None:
        """Создаёт список операций."""
        self._operations: list[IngredientOperation] = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        """Применяет операции к ингредиентам."""
        current = list(ingredients)

        for operation in self._operations:
            current = operation(current)
            print(f"[PIPELINE] {operation.__name__}: {current}")

        return current

    def __len__(self) -> int:
        """Возвращает количество операций."""
        return len(self._operations)

    def __iter__(self) -> Iterator[IngredientOperation]:
        """Возвращает итератор по операциям."""
        return iter(self._operations)
