"""Декораторы для функций обработки рецептов."""

import functools

from typing import Any, Callable

DecoratedFunction = Callable[..., Any]


def log_calls(func: DecoratedFunction) -> DecoratedFunction:
    """Выводит информацию о вызовах декорируемой функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Вызывает функцию и выводит её аргументы и результат."""
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}")

        result = func(*args, **kwargs)

        print(f"[LOG] Результат: {result}")
        return result

    return wrapper


def count_calls(func: DecoratedFunction) -> DecoratedFunction:
    """Считает количество вызовов декорируемой функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Увеличивает счётчик и вызывает исходную функцию."""
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[DecoratedFunction], DecoratedFunction]:
    """Создаёт декоратор для повторного выполнения функции."""

    def decorator(func: DecoratedFunction) -> DecoratedFunction:
        """Оборачивает функцию механизмом повторных попыток."""

        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            """Повторяет вызов функции при возникновении исключения."""
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if i == times - 1:
                        raise

        return wrapper

    return decorator
