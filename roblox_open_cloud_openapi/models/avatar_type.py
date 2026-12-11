from enum import StrEnum


class AvatarType(StrEnum):
    INVALID = "Invalid"
    R15 = "R15"
    R6 = "R6"

    def __str__(self) -> str:
        return str(self.value)
