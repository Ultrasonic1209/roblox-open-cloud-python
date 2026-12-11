from enum import StrEnum


class NoPriceStatus(StrEnum):
    CONTENTDELETED = "ContentDeleted"
    FREE = "Free"
    INEXPERIENCE = "InExperience"
    NORESELLERS = "NoResellers"
    OFFSALE = "OffSale"

    def __str__(self) -> str:
        return str(self.value)
