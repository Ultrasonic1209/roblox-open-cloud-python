from enum import StrEnum


class ReasonEnum(StrEnum):
    AUDIENCE = "Audience"
    CREATORELIGIBILITY = "CreatorEligibility"
    THRESHOLD = "Threshold"

    def __str__(self) -> str:
        return str(self.value)
