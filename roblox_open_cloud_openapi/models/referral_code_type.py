from enum import StrEnum


class ReferralCodeType(StrEnum):
    CUSTOM = "Custom"
    RANDOM = "Random"

    def __str__(self) -> str:
        return str(self.value)
