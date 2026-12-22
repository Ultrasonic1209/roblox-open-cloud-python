from enum import StrEnum


class PublishingFeeStatusEnum(StrEnum):
    EXEMPT = "Exempt"
    NOTAVAILABLE = "NotAvailable"
    NOTSUBMITTED = "NotSubmitted"
    PAID = "Paid"
    REFUNDED = "Refunded"

    def __str__(self) -> str:
        return str(self.value)
