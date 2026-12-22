from enum import StrEnum


class AudienceReachNoticeKeyEnum(StrEnum):
    ALLOWLISTSELFENROLLMENT = "allowlistSelfEnrollment"
    DISCOVERYBLOCKED = "discoveryBlocked"
    EXPANDREACH = "expandReach"
    EXPEDITEDCOMPLETED = "expeditedCompleted"
    EXPEDITEDPENDING = "expeditedPending"
    EXPEDITEDUPSELL = "expeditedUpsell"
    PUBLISHINGFEEUPSELL = "publishingFeeUpsell"
    PUBLISHINGTIERATRISK = "publishingTierAtRisk"
    RESTRICTED = "restricted"
    TEXTLIMITED = "textLimited"
    THRESHOLDATRISK = "thresholdAtRisk"
    UNDERREVIEW = "underReview"
    UNRATED = "unrated"

    def __str__(self) -> str:
        return str(self.value)
