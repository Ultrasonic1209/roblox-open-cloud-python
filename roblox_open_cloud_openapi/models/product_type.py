from enum import StrEnum


class ProductType(StrEnum):
    DEVELOPERPRODUCT = "DeveloperProduct"
    GAMEPASS = "GamePass"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
