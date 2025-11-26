import pytest
from report_app.reports.performance_report import PerformanceReport

class TestPerformanceReport:
    def setup_method(self):
        self.report = PerformanceReport()

    def test_basic_functionality(self):
        """Тест базовой функциональности отчета"""
        test_data = [
            {"position": "Developer", "performance": "4.5"},
            {"position": "Developer", "performance": "4.7"},
            {"position": "Manager", "performance": "4.9"},
        ]

        result = self.report.generate(test_data)

        assert len(result) == 2
        assert result[0]["position"] == "Manager"
        assert result[0]["performance"] == 4.9
        assert result[1]["position"] == "Developer"
        assert result[1]["performance"] == 4.6

    def test_multiple_positions(self):
        """Тест с несколькими должностями"""
        test_data = [
            {"position": "Developer", "performance": "4.5"},
            {"position": "Developer", "performance": "4.7"},
            {"position": "Manager", "performance": "4.9"},
            {"position": "QA", "performance": "4.3"},
            {"position": "QA", "performance": "4.4"},
            {"position": "QA", "performance": "4.5"},
        ]

        result = self.report.generate(test_data)

        assert len(result) == 3
        # должна быть по убыванию
        assert result[0]["position"] == "Manager"
        assert result[1]["position"] == "Developer"
        assert result[2]["position"] == "QA"

    def test_single_employee_per_position(self):
        """Тест когда на каждой должности по одному сотруднику"""
        test_data = [
            {"position": "Developer", "performance": "4.5"},
            {"position": "Manager", "performance": "4.9"},
            {"position": "QA", "performance": "4.3"},
        ]

        result = self.report.generate(test_data)

        assert len(result) == 3
        assert result[0]["performance"] == 4.9
        assert result[1]["performance"] == 4.5
        assert result[2]["performance"] == 4.3

    def test_empty_data(self):
        """Тест с пустыми данными"""
        result = self.report.generate([])
        assert result == []

    def test_negative_performance(self):
        """Тест с отрицательными значениями performance"""
        test_data = [
            {"position": "Developer", "performance": "-1.0"},
            {"position": "Developer", "performance": "2.0"},
            {"position": "Manager", "performance": "5.0"},
        ]

        result = self.report.generate(test_data)

        assert len(result) == 2
        assert result[0]["position"] == "Manager"
        assert result[0]["performance"] == 5.0
        assert result[1]["position"] == "Developer"
        assert result[1]["performance"] == 0.5

    def test_float_precision(self):
        """Тест точности вычислений с плавающей точкой"""
        test_data = [
            {"position": "Developer", "performance": "3.333"},
            {"position": "Developer", "performance": "3.333"},
            {"position": "Developer", "performance": "3.334"},
        ]

        result = self.report.generate(test_data)

        assert result[0]["performance"] == pytest.approx(3.333, 0.001)

    def test_case_sensitive_positions(self):
        """Тест чувствительности к регистру в названиях должностей"""
        test_data = [
            {"position": "developer", "performance": "4.0"},
            {"position": "Developer", "performance": "5.0"},
            {"position": "DEVELOPER", "performance": "3.0"},
        ]

        result = self.report.generate(test_data)

        # долны быть 3 разные группы
        assert len(result) == 3

    def test_report_name(self):
        """Тест имени отчета"""
        assert self.report.get_name() == "performance"