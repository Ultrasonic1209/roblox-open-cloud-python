from enum import StrEnum


class RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus(StrEnum):
    INVALID = "Invalid"
    PURCHASEFAILURE = "PurchaseFailure"
    PURCHASESUCCESS = "PurchaseSuccess"
    REFUNDED = "Refunded"

    def __str__(self) -> str:
        return str(self.value)
