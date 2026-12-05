from enum import StrEnum


class LuauExecutionSessionTaskView(StrEnum):
    BASIC = "BASIC"
    FULL = "FULL"

    def __str__(self) -> str:
        return str(self.value)
