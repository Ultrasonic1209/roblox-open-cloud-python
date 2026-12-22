from enum import StrEnum


class ContentMaturityEnum(StrEnum):
    MILD = "Mild"
    MINIMAL = "Minimal"
    MODERATE = "Moderate"
    RESTRICTED = "Restricted"
    UNRATED = "Unrated"

    def __str__(self) -> str:
        return str(self.value)
