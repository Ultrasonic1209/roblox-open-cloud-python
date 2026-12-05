from enum import StrEnum


class Role(StrEnum):
    INVALID = "Invalid"
    RESELLER = "Reseller"

    def __str__(self) -> str:
        return str(self.value)
