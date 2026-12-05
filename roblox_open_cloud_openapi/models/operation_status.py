from enum import StrEnum


class OperationStatus(StrEnum):
    FAILED = "Failed"
    INPROGRESS = "InProgress"
    PARTIALLYSUCCEEDED = "PartiallySucceeded"
    SUCCEEDED = "Succeeded"

    def __str__(self) -> str:
        return str(self.value)
