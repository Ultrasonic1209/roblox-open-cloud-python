from enum import StrEnum


class UniverseAnalyticsInsightsApiBenchmarkType(StrEnum):
    BENCHMARK_TYPE_GENRE = "BENCHMARK_TYPE_GENRE"
    BENCHMARK_TYPE_INVALID = "BENCHMARK_TYPE_INVALID"
    BENCHMARK_TYPE_SIMILARITY = "BENCHMARK_TYPE_SIMILARITY"

    def __str__(self) -> str:
        return str(self.value)
