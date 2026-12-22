from enum import StrEnum


class AgeBracketEnum(StrEnum):
    BETWEEN13AND18 = "Between13And18"
    OVER18 = "Over18"
    UNDER13 = "Under13"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
