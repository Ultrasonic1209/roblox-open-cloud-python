from enum import StrEnum


class AssetSubType(StrEnum):
    INVALID = "Invalid"
    PACKAGE = "Package"

    def __str__(self) -> str:
        return str(self.value)
