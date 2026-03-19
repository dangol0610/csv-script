"""Базовый класс для отчётов."""

from abc import ABC, abstractmethod
from typing import Any


class Report(ABC):
    """Базовый класс для всех отчётов."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Название отчёта, используемое в CLI."""
        pass

    @abstractmethod
    def calculate(self, data: list[dict[str, Any]]) -> list[tuple[str, Any]]:
        """
        Вычисляет отчёт на основе данных.

        Args:
            data: Список словарей с данными из CSV.

        Returns:
            Список кортежей (ключ_значения, значение) для отображения.
        """
        pass
