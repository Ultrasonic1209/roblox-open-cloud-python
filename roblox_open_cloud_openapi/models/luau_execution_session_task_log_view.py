from enum import StrEnum


class LuauExecutionSessionTaskLogView(StrEnum):
    FLAT = "FLAT"
    STRUCTURED = "STRUCTURED"

    def __str__(self) -> str:
        return str(self.value)
