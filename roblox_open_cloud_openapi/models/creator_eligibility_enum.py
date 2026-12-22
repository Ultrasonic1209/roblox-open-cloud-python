from enum import StrEnum


class CreatorEligibilityEnum(StrEnum):
    AGEESTIMATIONVERIFIED = "AgeEstimationVerified"
    HAS2SVENABLED = "Has2SVEnabled"
    HASACTIVESUBSCRIPTION = "HasActiveSubscription"
    HASROBLOXPREMIUM = "HasRobloxPremium"
    IDVERIFIED = "IdVerified"
    MODERATIONSTATUSOK = "ModerationStatusOk"
    PHONEVERIFIED = "PhoneVerified"

    def __str__(self) -> str:
        return str(self.value)
