"""Главный модуль CLI-приложения."""

import argparse
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from recipecli import __version__
from recipecli.analyzers import Recipe
from recipecli.decorators import log_calls
from recipecli.factories import (
    create_heater,
    create_marinator,
    create_slicer,
)
from recipecli.pipeline import CookingPipeline

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""

    parser = argparse.ArgumentParser(
        description="CLI-приложение для обработки рецептов."
    )

    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Путь к входному файлу."
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        default="data/output.txt",
        help="Путь к выходному файлу."
    )

    parser.add_argument(
        "-m", "--mode",
        type=str,
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы."
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод."
    )

    parser.add_argument(
        "--thickness",
        type=float,
        default=None,
        help="Толщина нарезки ингредиентов."
    )

    parser.add_argument(
        "--sauce",
        type=str,
        default=None,
        help="Соус для маринования."
    )

    parser.add_argument(
        "--temperature",
        type=int,
        default=None,
        help="Температура нагрева."
    )

    return parser.parse_args()


def mode_process(data: list[str], args: argparse.Namespace) -> list[str]:
    """Обрабатывает ингредиенты через конвейер."""

    operations = []

    if args.thickness is not None:
        operations.append(create_slicer(args.thickness))

    if args.sauce is not None:
        operations.append(create_marinator(args.sauce))

    if args.temperature is not None:
        operations.append(create_heater(args.temperature))

    if not operations:
        print("[WARNING] Параметры обработки не заданы.")
        write_log("WARNING", "Параметры обработки не заданы.")
        return data

    pipeline = CookingPipeline(operations)
    result = pipeline.process(data)

    for operation in operations:
        write_log(
            "INFO",
            f"Применена операция {operation.__name__}; "
            f"количество ингредиентов: {len(result)}"
        )

    return result


def mode_analyze(data: list[str], args: argparse.Namespace) -> list[str]:
    """Анализирует рецепт и возвращает обработанные ингредиенты."""

    recipe = Recipe(data)

    if args.thickness is not None:
        operation = create_slicer(args.thickness)
        recipe(operation)
        write_log(
            "INFO",
            f"Применена операция {operation.__name__}; "
            f"ингредиентов: {len(recipe)}"
        )

    if args.sauce is not None:
        operation = create_marinator(args.sauce)
        recipe(operation)
        write_log(
            "INFO",
            f"Применена операция {operation.__name__}; "
            f"ингредиентов: {len(recipe)}"
        )

    if args.temperature is not None:
        operation = create_heater(args.temperature)
        recipe(operation)
        write_log(
            "INFO",
            f"Применена операция {operation.__name__}; "
            f"ингредиентов: {len(recipe)}"
        )

    if not recipe.history():
        print("[WARNING] Параметры обработки не заданы.")
        write_log("WARNING", "Параметры обработки не заданы.")

    print("История операций:", recipe.history())
    print("Количество ингредиентов:", len(recipe))

    return recipe.get_ingredients()


def mode_stats(data: list[str], args: argparse.Namespace) -> list[str]:
    """Выводит статистику по ингредиентам."""

    recipe = Recipe(data)
    ingredients = recipe.get_ingredients()

    frequencies = Counter(ingredients)

    total = len(recipe)
    unique = len(frequencies)
    repeated = len(ingredients) - len(frequencies)

    print("Всего ингредиентов:", total)
    print("Уникальных ингредиентов:", unique)
    print("Повторяющихся ингредиентов:", repeated)

    write_log(
        "INFO",
        f"Статистика: всего {total}, уникальных {unique}, "
        f"повторяющихся {repeated}"
    )

    if ingredients:
        most_common = frequencies.most_common(1)[0]

        print(
            f"Самый частый ингредиент: "
            f"{most_common[0]} ({most_common[1]} раз)"
        )

        write_log(
            "INFO",
            f"Самый частый ингредиент: {most_common[0]} "
            f"({most_common[1]} раз)"
        )
    else:
        print("[WARNING] Список ингредиентов пуст.")
        write_log("WARNING", "Список ингредиентов пуст.")

    return ingredients


def load_data(input_path: str) -> list[str]:
    """Загружает ингредиенты из текстового файла."""

    path = Path(input_path)

    if not path.exists():
        raise FileNotFoundError(f"Файл не найден: {path}")

    if not path.is_file():
        raise IsADirectoryError(f"Указанный путь не является файлом: {path}")

    content = path.read_text(encoding="utf-8")

    return [
        line.strip()
        for line in content.splitlines()
        if line.strip()
    ]


def save_data(data: list[str], output_path: str) -> None:
    """Сохраняет обработанные ингредиенты в текстовый файл."""

    path = Path(output_path)

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text("\n".join(data), encoding="utf-8")


def write_log(level: str, message: str) -> None:
    """Записывает сообщение в журнал работы приложения."""

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with log_path.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] [{level}] {message}\n")


def main() -> int:
    """Запускает CLI-приложение."""

    args = parse_args()

    write_log("INFO", f"Запуск приложения версии {__version__}")
    write_log("INFO", f"Аргументы запуска: {args}")

    try:
        data = load_data(args.input)

    except FileNotFoundError as error:
        print(f"[ERROR] {error}")
        write_log("ERROR", str(error))
        return 1

    except IsADirectoryError as error:
        print(f"[ERROR] {error}")
        write_log("ERROR", str(error))
        return 1

    except PermissionError as error:
        print(f"[ERROR] Нет прав на чтение файла: {error}")
        write_log("ERROR", str(error))
        return 1

    except UnicodeDecodeError as error:
        print(f"[ERROR] Некорректная кодировка файла: {error}")
        write_log("ERROR", str(error))
        return 3

    write_log(
        "INFO",
        f"Загружен файл: {args.input} ({len(data)} ингредиентов)"
    )

    if not data:
        print("[WARNING] Входной файл пуст.")
        write_log("WARNING", "Входной файл пуст.")

    if args.mode == "process":
        handler = mode_process

    elif args.mode == "analyze":
        handler = mode_analyze

    elif args.mode == "stats":
        handler = mode_stats

    if args.verbose:
        handler = log_calls(handler)

    result = handler(data, args)

    try:
        save_data(result, args.output)

    except OSError as error:
        print(f"[ERROR] Не удалось сохранить файл: {error}")
        write_log("ERROR", str(error))
        return 2

    write_log(
        "INFO",
        f"Сохранён файл: {args.output} ({len(result)} ингредиентов)"
    )
    write_log("INFO", "Работа завершена.")

    return 0


if __name__ == "__main__":
    sys.exit(main())