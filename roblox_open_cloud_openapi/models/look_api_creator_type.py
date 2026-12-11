from enum import StrEnum


class LookApiCreatorType(StrEnum):
    GROUP = "Group"
    INVALID = "Invalid"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
