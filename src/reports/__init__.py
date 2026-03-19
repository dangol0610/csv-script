"""Реестр доступных отчётов."""

from .base import Report
from .median_coffee import MedianCoffeeReport

# Реестр отчётов: название -> класс отчёта
REPORTS: dict[str, type[Report]] = {
    "median-coffee": MedianCoffeeReport,
}


def get_report(name: str) -> Report:
    """
    Получает экземпляр отчёта по названию.

    Args:
        name: Название отчёта (из CLI).

    Returns:
        Экземпляр отчёта.

    Raises:
        ValueError: Если отчёт с таким названием не найден.
    """
    if name not in REPORTS:
        available = ", ".join(REPORTS.keys())
        raise ValueError(f"Неизвестный отчёт '{name}'. Доступные: {available}")
    return REPORTS[name]()
