from enum import StrEnum


class RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus(StrEnum):
    APPROVED = "Approved"
    INVALID = "Invalid"
    NOTMODERATED = "NotModerated"
    PENDING = "Pending"
    REJECTED = "Rejected"

    def __str__(self) -> str:
        return str(self.value)
