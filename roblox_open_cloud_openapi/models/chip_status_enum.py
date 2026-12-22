from enum import StrEnum


class ChipStatusEnum(StrEnum):
    AGES13PLUS = "Ages13Plus"
    AGES16PLUS = "Ages16Plus"
    AGES17PLUS = "Ages17Plus"
    AGES18PLUS = "Ages18Plus"
    AGES5PLUS = "Ages5Plus"
    AGES9PLUS = "Ages9Plus"
    ALLAGES = "AllAges"
    NEEDSATTENTION = "NeedsAttention"
    PLAYTEST = "Playtest"
    UNPLAYABLE = "Unplayable"

    def __str__(self) -> str:
        return str(self.value)
