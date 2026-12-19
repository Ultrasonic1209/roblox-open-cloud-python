from enum import StrEnum


class RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus(StrEnum):
    APPROVED = "Approved"
    INACTIVE = "Inactive"
    INVALID = "Invalid"
    NOTREQUESTED = "NotRequested"
    REJECTED = "Rejected"
    REQUESTED = "Requested"

    def __str__(self) -> str:
        return str(self.value)
