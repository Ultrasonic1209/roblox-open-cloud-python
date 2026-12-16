from enum import StrEnum


class TransactionVariantEnum(StrEnum):
    EXPEDITED = "Expedited"
    PUBLISHFEE = "PublishFee"

    def __str__(self) -> str:
        return str(self.value)
