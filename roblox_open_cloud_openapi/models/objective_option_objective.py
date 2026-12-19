from enum import StrEnum


class ObjectiveOptionObjective(StrEnum):
    ENGAGEMENT = "ENGAGEMENT"
    LONG_PLAYS = "LONG_PLAYS"
    PLAYS = "PLAYS"
    ROBUX_SPEND = "ROBUX_SPEND"

    def __str__(self) -> str:
        return str(self.value)
