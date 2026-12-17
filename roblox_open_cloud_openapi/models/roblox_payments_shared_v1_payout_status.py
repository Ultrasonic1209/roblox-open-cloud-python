from enum import StrEnum


class RobloxPaymentsSharedV1PayoutStatus(StrEnum):
    PAYOUT_STATUS_FAILED = "PAYOUT_STATUS_FAILED"
    PAYOUT_STATUS_INVALID = "PAYOUT_STATUS_INVALID"
    PAYOUT_STATUS_PENDING = "PAYOUT_STATUS_PENDING"
    PAYOUT_STATUS_SUCCEEDED = "PAYOUT_STATUS_SUCCEEDED"

    def __str__(self) -> str:
        return str(self.value)
