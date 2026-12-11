from enum import StrEnum


class CatalogItemRestriction(StrEnum):
    COLLECTIBLE = "Collectible"
    INVALID = "Invalid"
    LIMITED = "Limited"
    LIMITEDUNIQUE = "LimitedUnique"
    LIVE = "Live"
    RTHRO = "Rthro"

    def __str__(self) -> str:
        return str(self.value)
