from enum import StrEnum


class RobloxGroupsApiCustomFormsFieldModelType(StrEnum):
    CHECKBOX = "Checkbox"
    INVALID = "Invalid"
    RADIO = "Radio"

    def __str__(self) -> str:
        return str(self.value)
