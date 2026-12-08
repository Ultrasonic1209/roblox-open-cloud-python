from enum import StrEnum


class KindOneofCase(StrEnum):
    BOOLVALUE = "BoolValue"
    LISTVALUE = "ListValue"
    NONE = "None"
    NULLVALUE = "NullValue"
    NUMBERVALUE = "NumberValue"
    STRINGVALUE = "StringValue"
    STRUCTVALUE = "StructValue"

    def __str__(self) -> str:
        return str(self.value)
