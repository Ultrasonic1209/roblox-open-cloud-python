from enum import StrEnum


class FallbackType(StrEnum):
    HOME = "Home"
    INVALID = "Invalid"
    PROFILE = "Profile"

    def __str__(self) -> str:
        return str(self.value)
