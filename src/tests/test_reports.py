"""Тесты для отчёта median-coffee."""


from reports.median_coffee import MedianCoffeeReport


class TestMedianCoffeeReport:
    """Тесты для MedianCoffeeReport."""

    def test_name(self):
        """Проверка названия отчёта."""
        report = MedianCoffeeReport()
        assert report.name == "median-coffee"

    def test_calculate_single_student_single_entry(self):
        """Один студент, одна запись."""
        report = MedianCoffeeReport()
        data = [{"student": "Алексей", "coffee_spent": "500"}]
        result = report.calculate(data)
        assert result == [("Алексей", 500.0)]

    def test_calculate_single_student_multiple_entries(self):
        """Один студент, несколько записей — медиана."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Алексей", "coffee_spent": "400"},
            {"student": "Алексей", "coffee_spent": "500"},
            {"student": "Алексей", "coffee_spent": "600"},
        ]
        result = report.calculate(data)
        # Медиана [400, 500, 600] = 500
        assert result == [("Алексей", 500.0)]

    def test_calculate_multiple_students(self):
        """Несколько студентов."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Алексей", "coffee_spent": "500"},
            {"student": "Мария", "coffee_spent": "200"},
            {"student": "Алексей", "coffee_spent": "600"},
            {"student": "Мария", "coffee_spent": "300"},
        ]
        result = report.calculate(data)
        # Алексей: медиана [500, 600] = 550
        # Мария: медиана [200, 300] = 250
        # Сортировка по убыванию
        assert result == [("Алексей", 550.0), ("Мария", 250.0)]

    def test_calculate_sorting_descending(self):
        """Проверка сортировки по убыванию."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Студент1", "coffee_spent": "100"},
            {"student": "Студент2", "coffee_spent": "500"},
            {"student": "Студент3", "coffee_spent": "300"},
        ]
        result = report.calculate(data)
        assert result == [
            ("Студент2", 500.0),
            ("Студент3", 300.0),
            ("Студент1", 100.0),
        ]

    def test_calculate_even_count_median(self):
        """Медиана для чётного количества значений."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Алексей", "coffee_spent": str(x)} for x in [100, 200, 300, 400]
        ]
        result = report.calculate(data)
        # Медиана [100, 200, 300, 400] = (200 + 300) / 2 = 250
        assert result == [("Алексей", 250.0)]

    def test_calculate_empty_data(self):
        """Пустые данные."""
        report = MedianCoffeeReport()
        data = []
        result = report.calculate(data)
        assert result == []
