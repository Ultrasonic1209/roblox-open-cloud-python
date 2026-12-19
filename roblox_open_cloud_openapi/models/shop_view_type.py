from enum import StrEnum


class ShopViewType(StrEnum):
    BASE = "Base"
    FULL = "Full"

    def __str__(self) -> str:
        return str(self.value)
