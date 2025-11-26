from .reports.base_report import BaseReport
from .reports.performance_report import PerformanceReport


class ReportFactory:
    @staticmethod
    def create_report(report_name: str) -> BaseReport:
        reports = {
            "performance": PerformanceReport,
            # здесь добавлять новые отчеты
            # пример
            #'skills': SkillsReport отчет сколько сотрудников влдаеют нужной технологией
        }
        if report_name not in reports:
            raise ValueError(f"Unknown report: {report_name}")

        return reports[report_name]()
