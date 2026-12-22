from enum import StrEnum


class SelectStatusEnum(StrEnum):
    ELIGIBLE = "Eligible"
    NOTAPPLICABLE = "NotApplicable"
    NOTELIGIBLE = "NotEligible"

    def __str__(self) -> str:
        return str(self.value)
