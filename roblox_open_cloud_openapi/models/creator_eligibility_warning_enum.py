from enum import StrEnum


class CreatorEligibilityWarningEnum(StrEnum):
    PARENTLINKEXPIRATION = "parentLinkExpiration"
    PLUSEXPIRATION = "plusExpiration"
    PLUSGRANTENDINGSOON = "plusGrantEndingSoon"
    PLUSGRANTEXPIRED = "plusGrantExpired"
    PLUSGRANTGRACEPERIOD = "plusGrantGracePeriod"

    def __str__(self) -> str:
        return str(self.value)
