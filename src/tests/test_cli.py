"""Тесты для CLI."""

import os
import subprocess
import sys
from pathlib import Path

# Получаем путь к src для PYTHONPATH
SRC_PATH = str(Path(__file__).parent.parent)


class TestCLI:
    """Тесты для командной строки."""

    def _run_cli(
        self, args: list[str], env: dict | None = None
    ) -> subprocess.CompletedProcess:
        """Запускает CLI с указанными аргументами."""
        full_env = os.environ.copy()
        full_env["PYTHONPATH"] = SRC_PATH
        if env:
            full_env.update(env)

        return subprocess.run(
            [sys.executable, "-m", "src.main"] + args,
            capture_output=True,
            text=True,
            env=full_env,
        )

    def test_cli_help(self):
        """Проверка вывода справки."""
        result = self._run_cli(["--help"])
        assert result.returncode == 0
        assert "--files" in result.stdout
        assert "--report" in result.stdout

    def test_cli_missing_files(self):
        """Отсутствие аргумента --files."""
        result = self._run_cli(["--report", "median-coffee"])
        assert result.returncode != 0

    def test_cli_missing_report(self):
        """Отсутствие аргумента --report."""
        result = self._run_cli(["--files", "data.csv"])
        assert result.returncode != 0

    def test_cli_nonexistent_file(self):
        """Несуществующий файл."""
        result = self._run_cli(
            ["--files", "/nonexistent/file.csv", "--report", "median-coffee"]
        )
        assert result.returncode == 1
        assert "Файл не найден" in result.stderr

    def test_cli_invalid_report(self, tmp_path: Path):
        """Неизвестный отчёт."""
        csv_file = tmp_path / "data.csv"
        csv_file.write_text("student,coffee_spent\nАлексей,500\n", encoding="utf-8")

        result = self._run_cli(["--files", str(csv_file), "--report", "unknown-report"])
        assert result.returncode == 1
        assert "Неизвестный отчёт" in result.stderr

    def test_cli_median_coffee_report(self, tmp_path: Path):
        """Запуск отчёта median-coffee."""
        csv_file = tmp_path / "data.csv"
        csv_file.write_text(
            "student,coffee_spent\nАлексей,500\nМария,200\n",
            encoding="utf-8",
        )

        result = self._run_cli(["--files", str(csv_file), "--report", "median-coffee"])
        assert result.returncode == 0
        assert "Алексей" in result.stdout
        assert "Мария" in result.stdout
        assert "median-coffee" in result.stdout
