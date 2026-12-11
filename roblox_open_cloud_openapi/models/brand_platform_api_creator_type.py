from enum import StrEnum


class BrandPlatformApiCreatorType(StrEnum):
    GROUP = "group"
    INVALID = "invalid"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
