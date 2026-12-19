from enum import StrEnum


class FiatPaidAccessServiceRobloxGlobalEntitiesV1EntityIdWildcard(StrEnum):
    ANY = "Any"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
