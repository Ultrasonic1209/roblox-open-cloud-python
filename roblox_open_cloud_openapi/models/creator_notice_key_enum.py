from enum import StrEnum


class CreatorNoticeKeyEnum(StrEnum):
    CURRENTTIERALLOWLISTED = "currentTierAllowlisted"
    PARENTLINKEXPIRATION = "parentLinkExpiration"
    PLUSELIGIBILITY = "plusEligibility"
    PLUSGRANTENDINGSOON = "plusGrantEndingSoon"
    PLUSGRANTEXPIRED = "plusGrantExpired"
    PLUSGRANTGRACEPERIOD = "plusGrantGracePeriod"

    def __str__(self) -> str:
        return str(self.value)
