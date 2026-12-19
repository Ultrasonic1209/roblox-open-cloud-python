from enum import StrEnum


class ScopeType(StrEnum):
    UNIVERSE = "Universe"

    def __str__(self) -> str:
        return str(self.value)
