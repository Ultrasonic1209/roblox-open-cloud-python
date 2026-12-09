from enum import StrEnum


class RobloxGroupsApiCustomFormsModelVertical(StrEnum):
    ANNOUNCEMENTS = "Announcements"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
