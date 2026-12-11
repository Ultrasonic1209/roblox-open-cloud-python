from enum import StrEnum


class CreatorInvoiceReadinessRequirement(StrEnum):
    ACCOUNTINFO = "accountInfo"
    INVALID = "invalid"
    INVOICINGCONTACT = "invoicingContact"

    def __str__(self) -> str:
        return str(self.value)
