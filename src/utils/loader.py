"""Загрузчик данных из CSV-файлов."""

import csv
from pathlib import Path
from typing import Any


class FileNotFoundError(Exception):
    """Файл не найден."""

    pass


def load_csv_files(file_paths: list[str]) -> list[dict[str, Any]]:
    """
    Загружает данные из нескольких CSV-файлов.

    Args:
        file_paths: Список путей к файлам.

    Returns:
        Объединённый список словарей с данными из всех файлов.

    Raises:
        FileNotFoundError: Если один из файлов не существует.
    """
    all_data: list[dict[str, Any]] = []

    for path_str in file_paths:
        path = Path(path_str)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {path_str}")

        with open(path, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_data.append(row)

    return all_data
