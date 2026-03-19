"""Тесты для загрузчика CSV."""

from pathlib import Path

import pytest

from utils.loader import FileNotFoundError, load_csv_files


class TestLoadCsvFiles:
    """Тесты для функции load_csv_files."""

    def test_load_single_file(self, tmp_path: Path):
        """Загрузка одного файла."""
        csv_file = tmp_path / "data.csv"
        csv_file.write_text(
            "student,coffee_spent\nАлексей,500\nМария,200\n", encoding="utf-8"
        )

        result = load_csv_files([str(csv_file)])

        assert len(result) == 2
        assert result[0] == {"student": "Алексей", "coffee_spent": "500"}
        assert result[1] == {"student": "Мария", "coffee_spent": "200"}

    def test_load_multiple_files(self, tmp_path: Path):
        """Загрузка нескольких файлов."""
        file1 = tmp_path / "data1.csv"
        file1.write_text("student,coffee_spent\nАлексей,500\n", encoding="utf-8")

        file2 = tmp_path / "data2.csv"
        file2.write_text("student,coffee_spent\nМария,200\n", encoding="utf-8")

        result = load_csv_files([str(file1), str(file2)])

        assert len(result) == 2
        assert result[0] == {"student": "Алексей", "coffee_spent": "500"}
        assert result[1] == {"student": "Мария", "coffee_spent": "200"}

    def test_load_file_not_found(self):
        """Файл не найден."""
        with pytest.raises(FileNotFoundError, match="Файл не найден"):
            load_csv_files(["/nonexistent/path/file.csv"])

    def test_load_empty_file(self, tmp_path: Path):
        """Пустой файл (только заголовок)."""
        csv_file = tmp_path / "empty.csv"
        csv_file.write_text("student,coffee_spent\n", encoding="utf-8")

        result = load_csv_files([str(csv_file)])

        assert result == []

    def test_load_file_with_unicode(self, tmp_path: Path):
        """Файл с Unicode символами."""
        csv_file = tmp_path / "unicode.csv"
        csv_file.write_text(
            "student,coffee_spent\nИван Кузнецов,600\n", encoding="utf-8"
        )

        result = load_csv_files([str(csv_file)])

        assert len(result) == 1
        assert result[0]["student"] == "Иван Кузнецов"
