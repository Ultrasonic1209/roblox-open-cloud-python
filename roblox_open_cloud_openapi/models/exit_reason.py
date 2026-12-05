from enum import StrEnum


class ExitReason(StrEnum):
    ACTIVE = "Active"
    CRASHED = "Crashed"
    ENDED = "Ended"

    def __str__(self) -> str:
        return str(self.value)
