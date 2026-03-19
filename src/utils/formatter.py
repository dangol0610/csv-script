"""Форматирование вывода отчётов."""

from typing import Any

from tabulate import tabulate


def format_report(
    title: str,
    data: list[tuple[str, Any]],
    headers: tuple[str, str] = ("Студент", "Значение"),
) -> str:
    """
    Форматирует отчёт в виде таблицы.

    Args:
        title: Заголовок отчёта.
        data: Список кортежей (имя, значение).
        headers: Заголовки колонок.

    Returns:
        Отформатированная строка с таблицей.
    """
    table = tabulate(data, headers=headers, tablefmt="grid")
    return f"{title}\n{table}"
