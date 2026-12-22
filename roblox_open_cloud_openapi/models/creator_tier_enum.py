from enum import StrEnum


class CreatorTierEnum(StrEnum):
    BLOCKED = "Blocked"
    EVERYONE = "Everyone"
    PRIVATE = "Private"
    TRUSTED = "Trusted"

    def __str__(self) -> str:
        return str(self.value)
