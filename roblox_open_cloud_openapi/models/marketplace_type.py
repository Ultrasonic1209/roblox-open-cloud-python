from enum import StrEnum


class MarketplaceType(StrEnum):
    CREATOR = "Creator"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
