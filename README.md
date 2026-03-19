# CSV Script — Обработка отчётов о подготовке к экзаменам

Скрипт для обработки CSV-файлов с данными о подготовке студентов и формирования отчётов.

## Инструменты

- **uv** — управление зависимостями и виртуальным окружением
- **ruff** — линтинг и форматирование кода
- **pytest** — тестирование
- **tabulate** — вывод отчётов в виде таблиц

## Установка

```bash
# Создание виртуального окружения и установка зависимостей
uv sync --dev

# Или через pip
pip install -e ".[dev]"
```

## Использование

```bash
python -m src.main --files <файлы> --report <отчёт>
```

### Параметры

- `--files` — один или несколько CSV-файлов с данными
- `--report` — название отчёта

### Примеры

**Отчёт по медиане трат на кофе:**

```bash
python3 src/main.py --files files/math.csv --report median-coffee
```

**Несколько файлов:**

```bash
python3 src/main.py --files files/math.csv files/physics.csv files/programming.csv --report median-coffee
```

## Пример работы

![Пример запуска](docs/screen.png)

## Формат данных

CSV должен содержать колонки:
- `student` — имя студента
- `coffee_spent` — сумма трат на кофе

Остальные колонки игнорируются.

## Добавление новых отчётов

1. Создайте класс отчёта в `src/reports/`:

```python
from reports.base import Report

class MyReport(Report):
    @property
    def name(self) -> str:
        return "my-report"

    def calculate(self, data):
        # логика расчёта
        return [("key", value)]
```

2. Зарегистрируйте в `src/reports/__init__.py`:

```python
from .my_report import MyReport

REPORTS = {
    "median-coffee": MedianCoffeeReport,
    "my-report": MyReport,  # новый отчёт
}
```

## Разработка

```bash
# Запуск тестов
pytest

# Покрытие
pytest --cov=src

# Линтинг и форматирование
ruff check src/        # проверка
ruff format src/       # форматирование
ruff check --fix src/  # исправить автоматические ошибки
```
