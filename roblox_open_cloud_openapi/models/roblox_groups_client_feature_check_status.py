from enum import StrEnum


class RobloxGroupsClientFeatureCheckStatus(StrEnum):
    ACTIONABLE = "Actionable"
    DENIED = "Denied"
    GRANTED = "Granted"

    def __str__(self) -> str:
        return str(self.value)
