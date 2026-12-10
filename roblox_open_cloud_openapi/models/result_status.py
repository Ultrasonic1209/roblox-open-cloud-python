from enum import StrEnum


class ResultStatus(StrEnum):
    RESULT_STATUS_AVAILABLE = "RESULT_STATUS_AVAILABLE"
    RESULT_STATUS_DENIED = "RESULT_STATUS_DENIED"
    RESULT_STATUS_FAILED = "RESULT_STATUS_FAILED"
    RESULT_STATUS_INVALID = "RESULT_STATUS_INVALID"

    def __str__(self) -> str:
        return str(self.value)
