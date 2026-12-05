from enum import StrEnum


class VerificationType(StrEnum):
    AGEESTIMATION = "AgeEstimation"
    ID = "Id"
    INVALID = "Invalid"
    PHONE = "Phone"

    def __str__(self) -> str:
        return str(self.value)
