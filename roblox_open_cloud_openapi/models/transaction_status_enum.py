from enum import StrEnum


class TransactionStatusEnum(StrEnum):
    CHARGED = "Charged"
    PENDING = "Pending"
    REFUNDED = "Refunded"
    REFUNDING = "Refunding"

    def __str__(self) -> str:
        return str(self.value)
