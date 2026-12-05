from enum import StrEnum


class QuotaDurationType(StrEnum):
    DAY = "Day"
    INVALID = "Invalid"
    MONTH = "Month"

    def __str__(self) -> str:
        return str(self.value)
