from collections import defaultdict

from .base_report import BaseReport


class PerformanceReport(BaseReport):
    def generate(self, data: list[dict]) -> list[dict]:
        """Получаем на вход список данных"""

        position_stats = defaultdict(
            list
        )  # формирует словарь где вместо выдачи ошибки при добавления несуществующего ключа будет добавляться ключ со значение []
        for row in data:
            position = row["position"]
            performance = float(row["performance"])
            position_stats[position].append(performance)

        result = []
        for position, performance in position_stats.items():
            avg_performance = sum(performance) / len(performance)
            result.append(
                {"position": position, "performance": round(avg_performance, 2)}
            )
        # сортирую по значению performance по убыванию
        return sorted(result, key=lambda x: x["performance"], reverse=True)

    def get_name(self):
        return "performance"
