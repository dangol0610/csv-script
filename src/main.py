"""CLI для обработки CSV-файлов с отчётами."""

import argparse
import sys

from reports import get_report
from utils.formatter import format_report
from utils.loader import FileNotFoundError, load_csv_files


def parse_args() -> argparse.Namespace:
    """Парсит аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Обработка CSV-файлов с отчётами о подготовке к экзаменам"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV-файлам с данными",
    )
    parser.add_argument(
        "--report",
        required=True,
        help="Название отчёта (например, median-coffee)",
    )
    return parser.parse_args()


def main() -> int:
    """Точка входа."""
    args = parse_args()

    try:
        # Загружаем данные из всех файлов
        data = load_csv_files(args.files)

        # Получаем отчёт
        report = get_report(args.report)

        # Вычисляем отчёт
        result = report.calculate(data)

        # Форматируем и выводим
        output = format_report(
            f"Отчёт: {report.name}",
            result,
            headers=("student", "median_coffee"),
        )
        print(output)

        return 0

    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
