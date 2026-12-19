from enum import StrEnum


class FiatPaidAccessServiceRobloxGlobalIdsV1EntityIdValueOneofOneofCase(StrEnum):
    ENUMORDINAL = "EnumOrdinal"
    LONGVALUE = "LongValue"
    NONE = "None"
    STRINGVALUE = "StringValue"
    UUIDVALUE = "UuidValue"
    WILDCARDVALUE = "WildcardValue"

    def __str__(self) -> str:
        return str(self.value)
