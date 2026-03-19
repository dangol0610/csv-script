"""Отчёт: медиана трат на кофе по студентам."""

from statistics import median
from typing import Any

from .base import Report


class MedianCoffeeReport(Report):
    """Отчёт по медиане трат на кофе для каждого студента."""

    @property
    def name(self) -> str:
        return "median-coffee"

    def calculate(self, data: list[dict[str, Any]]) -> list[tuple[str, float]]:
        """
        Вычисляет медиану трат на кофе по каждому студенту.

        Args:
            data: Список записей с полями student, coffee_spent.

        Returns:
            Список кортежей (студент, медиана_трат), отсортированный по убыванию.
        """
        # Группируем траты по студентам
        student_spending: dict[str, list[float]] = {}
        for row in data:
            student = row["student"]
            spent = float(row["coffee_spent"])
            student_spending.setdefault(student, []).append(spent)

        # Вычисляем медиану для каждого студента
        result = [
            (student, median(spending_list))
            for student, spending_list in student_spending.items()
        ]

        # Сортируем по убыванию медианы
        result.sort(key=lambda x: x[1], reverse=True)

        return result
