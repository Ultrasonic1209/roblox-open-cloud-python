from enum import StrEnum


class RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus(StrEnum):
    ELIGIBLE = "Eligible"
    EXCEEDEDLIMIT = "ExceededLimit"
    EXPIRED = "Expired"
    INVALID = "Invalid"
    NOTPURCHASED = "NotPurchased"
    REFUNDED = "Refunded"

    def __str__(self) -> str:
        return str(self.value)
