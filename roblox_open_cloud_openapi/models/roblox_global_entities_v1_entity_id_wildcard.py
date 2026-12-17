from enum import StrEnum


class RobloxGlobalEntitiesV1EntityIdWildcard(StrEnum):
    ENTITY_ID_WILDCARD_ANY = "ENTITY_ID_WILDCARD_ANY"
    ENTITY_ID_WILDCARD_INVALID = "ENTITY_ID_WILDCARD_INVALID"

    def __str__(self) -> str:
        return str(self.value)
