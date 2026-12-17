from enum import StrEnum


class MarketplaceFiatServiceModelsPriceFilter(StrEnum):
    ALL = "All"
    FREEONLY = "FreeOnly"
    INVALID = "Invalid"
    PAIDONLY = "PaidOnly"

    def __str__(self) -> str:
        return str(self.value)
