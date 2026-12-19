from enum import StrEnum


class ShopsApiProductType(StrEnum):
    DEVELOPERPRODUCT = "DeveloperProduct"
    GAMEPASS = "GamePass"

    def __str__(self) -> str:
        return str(self.value)
