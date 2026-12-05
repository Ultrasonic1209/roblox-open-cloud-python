from enum import StrEnum


class VerificationStatus(StrEnum):
    INVALID = "Invalid"
    UNVERIFIED = "Unverified"
    VERIFIED = "Verified"

    def __str__(self) -> str:
        return str(self.value)
