from enum import StrEnum


class HighlyEngagedPlayersStatusEnum(StrEnum):
    ELIGIBLE = "Eligible"
    EXEMPT = "Exempt"
    NOTAPPLICABLE = "NotApplicable"
    NOTELIGIBLE = "NotEligible"

    def __str__(self) -> str:
        return str(self.value)
