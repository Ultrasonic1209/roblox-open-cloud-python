from enum import StrEnum


class RobloxGroupsApiCustomFormsModelFormType(StrEnum):
    INVALID = "Invalid"
    POLL = "Poll"

    def __str__(self) -> str:
        return str(self.value)
