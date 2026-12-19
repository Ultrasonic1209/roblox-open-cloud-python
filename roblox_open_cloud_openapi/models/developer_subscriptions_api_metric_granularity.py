from enum import StrEnum


class DeveloperSubscriptionsApiMetricGranularity(StrEnum):
    DAY = "Day"
    INVALID = "Invalid"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
