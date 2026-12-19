from enum import StrEnum


class ExternalEligibility(StrEnum):
    ELIGIBLE = "Eligible"
    INELIGIBLE = "Ineligible"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
