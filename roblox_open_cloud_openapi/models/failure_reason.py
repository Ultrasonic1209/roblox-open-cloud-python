from enum import StrEnum


class FailureReason(StrEnum):
    INTERNALERROR = "internalError"
    INVALID = "invalid"
    INVALIDINPUT = "invalidInput"
    NOTFOUND = "notFound"
    UNAUTHORIZED = "unauthorized"

    def __str__(self) -> str:
        return str(self.value)
