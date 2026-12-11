from enum import StrEnum


class ModerationStatus(StrEnum):
    APPROVED = "Approved"
    INVALID = "Invalid"
    MODERATED = "Moderated"
    PENDING = "Pending"

    def __str__(self) -> str:
        return str(self.value)
