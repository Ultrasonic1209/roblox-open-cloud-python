from enum import StrEnum


class UniverseAudienceReachEnum(StrEnum):
    AGES13PLUS = "Ages13Plus"
    AGES16PLUS = "Ages16Plus"
    AGES16PLUSANDTRUSTEDFRIENDS = "Ages16PlusAndTrustedFriends"
    AGES17PLUS = "Ages17Plus"
    AGES18PLUS = "Ages18Plus"
    AGES5PLUS = "Ages5Plus"
    AGES9PLUS = "Ages9Plus"
    ALLAGES = "AllAges"
    PERSONALUSE = "PersonalUse"
    PRIVATE = "Private"

    def __str__(self) -> str:
        return str(self.value)
