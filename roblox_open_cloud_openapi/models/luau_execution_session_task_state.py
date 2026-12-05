from enum import StrEnum


class LuauExecutionSessionTaskState(StrEnum):
    CANCELLED = "CANCELLED"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    PROCESSING = "PROCESSING"
    QUEUED = "QUEUED"

    def __str__(self) -> str:
        return str(self.value)
