from enum import StrEnum


class CreatorContactType(StrEnum):
    BILLING = "billing"
    INVALID = "invalid"
    INVOICING = "invoicing"
    LEGAL = "legal"

    def __str__(self) -> str:
        return str(self.value)
