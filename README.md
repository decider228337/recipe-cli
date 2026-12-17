# Recipe CLI

Консольное приложение для обработки ингредиентов рецептов с помощью фабрик-замыканий и конвейера операций.

**GitHub:** https://github.com/decider228337/recipe-cli

## 1. Описание проекта

**Recipe CLI** — CLI-приложение на Python, позволяющее обрабатывать списки ингредиентов, анализировать рецепты и получать статистику.

Приложение поддерживает три операции:
- Нарезка ингредиентов с заданной толщиной.
- Маринование ингредиентов с заданным соусом.
- Нагрев ингредиентов до заданной температуры.

## 2. Вариант и предметная область

- Лабораторная работа № 8: вариант **Closure_3**.
- Предметная область: ингредиенты и рецепты.
- Тип данных: `list[str]`.
- Название Python-пакета: `recipecli`.

Проект реализован на основе четырёх заданий лабораторной работы № 8: фабрики-замыкания, декораторы, класс-анализатор и класс-конвейер.

## 3. Формат входных данных

Для хранения данных используется формат TXT.

Каждый ингредиент записывается на отдельной строке.

Этот формат выбран потому, что входные данные представляют собой простой список строк, не требующий хранения дополнительных полей и сложной структуры.

## 4. Структура проекта

```text
recipe-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.txt
├── src/
│   └── recipecli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
├── tests/
│   ├── __init__.py
│   ├── test_factories.py
│   ├── test_decorators.py
│   ├── test_analyzers.py
│   └── test_pipeline.py
└── examples/
```

## 5. Требования

- Python 3.9 или новее.
- Внешние библиотеки не требуются.
- Используются только стандартные библиотеки Python.

## 6. Установка и запуск

Клонировать репозиторий:

```bash
git clone https://github.com/decider228337/recipe-cli.git
cd recipe-cli
```

Создать виртуальное окружение:

```bash
python -m venv .venv
```

Активировать его в Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Установить зависимости:

```bash
python -m pip install -r requirements.txt
```

Настроить путь к пакету `src` в Windows PowerShell:

```powershell
$env:PYTHONPATH = "$PWD\src"
```

После этого приложение можно запускать из корневой папки проекта.

## 7. Пример входных данных

Файл `data/input.txt`:

```text
carrot
cucumber
tomato
potato
```

Каждая строка представляет собой отдельный ингредиент.

## 8. Аргументы командной строки

| Аргумент | Тип | Значение по умолчанию | Назначение |
|---|---|---|---|
| `-i`, `--input` | str | Обязательный | Путь к входному файлу |
| `-o`, `--output` | str | `data/output.txt` | Путь к выходному файлу |
| `-m`, `--mode` | str | `process` | Режим работы |
| `-v`, `--verbose` | flag | `False` | Подробное логирование |
| `--thickness` | float | `None` | Толщина нарезки |
| `--sauce` | str | `None` | Соус для маринования |
| `--temperature` | int | `None` | Температура нагрева |
| `-h`, `--help` | — | — | Справка |

Поддерживаемые режимы:

- `process` — обработка ингредиентов через конвейер.
- `analyze` — обработка через класс-анализатор с выводом истории операций.
- `stats` — получение статистики по ингредиентам.

## 9. Примеры запуска

Просмотр справки:

```bash
python main.py --help
```

Обработка ингредиентов через конвейер:

```bash
python main.py -i data/input.txt -o data/output.txt --mode process --thickness 2.5 --sauce tomato --temperature 180
```

Анализ рецепта:

```bash
python main.py -i data/input.txt --mode analyze --thickness 2.5 --sauce tomato
```

Получение статистики:

```bash
python main.py -i data/input.txt --mode stats
```

Запуск с подробным логированием:

```bash
python main.py -i data/input.txt --mode process --thickness 2.5 -v
```

## 10. Тестирование и отчёт

Для запуска автоматических тестов используется команда:

```bash
python -m unittest discover tests -v
```

В проекте реализовано 13 тестов. Все тесты успешно проходят.

### Проверка обработки ошибок

| Сценарий | Результат | Код выхода |
|---|---|---|
| Успешная обработка файла | Файл сохранён | 0 |
| Входной файл не найден | Сообщение об ошибке | 1 |
| Вместо файла указана папка | Сообщение об ошибке | 1 |
| Пустой входной файл | Предупреждение | 0 |
| Некорректная кодировка | Сообщение об ошибке | 3 |
| Ошибка сохранения результата | Сообщение об ошибке | 2 |

### Пример содержимого журнала

Журнал работы приложения сохраняется в `data/app.log`.

```text
[2026-12-17 09:02:10] [INFO] Запуск приложения версии 1.0.0
[2026-12-17 09:02:10] [INFO] Аргументы запуска: Namespace(input='data/empty.txt', output='data/output.txt', mode='process', verbose=False, thickness=None, sauce=None, temperature=None)
[2026-12-17 09:02:10] [INFO] Загружен файл: data/empty.txt (0 ингредиентов)
[2026-12-17 09:02:10] [WARNING] Входной файл пуст.
[2026-12-17 09:02:10] [WARNING] Параметры обработки не заданы.
[2026-12-17 09:02:10] [INFO] Сохранён файл: data/output.txt (0 ингредиентов)
[2026-12-17 09:02:10] [INFO] Работа завершена.
```

### История Git

* 9695634 (HEAD -> main, origin/main) docs: update README with repository information
*   fbf6a52 merge: integrate CLI branch
|\
| * 95b83cb (origin/feature/cli, feature/cli) data: add sample recipe ingredients
| * 0fa0845 feat: add CLI application with argparse
|/
*   bf791fb merge: integrate refactoring branch
|\
| * 7a7bb02 (origin/feature/refactoring, feature/refactoring) test: add unit tests for recipe modules
| * 5fdca11 refactor: organize recipe logic into package modules
|/
* b5a7f28 chore: initialize project configuration

## Автор

- ФИО: Перетыкин Роман Константинович
- Группа: ИТ-1

