from enum import StrEnum


class RecommendedEventType(StrEnum):
    CUSTOMEVENTS = "CustomEvents"
    ECONOMYEVENTS = "EconomyEvents"
    INVALID = "Invalid"
    JOURNEYEVENTS = "JourneyEvents"
    PROGRESSIONEVENTS = "ProgressionEvents"

    def __str__(self) -> str:
        return str(self.value)
