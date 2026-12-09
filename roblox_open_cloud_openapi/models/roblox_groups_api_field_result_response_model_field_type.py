from enum import StrEnum


class RobloxGroupsApiFieldResultResponseModelFieldType(StrEnum):
    CHECKBOX = "Checkbox"
    INVALID = "Invalid"
    RADIO = "Radio"

    def __str__(self) -> str:
        return str(self.value)
