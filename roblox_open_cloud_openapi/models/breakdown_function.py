from enum import StrEnum


class BreakdownFunction(StrEnum):
    BREAKDOWN_FUNCTION_INVALID = "BREAKDOWN_FUNCTION_INVALID"
    BREAKDOWN_FUNCTION_TOP_N = "BREAKDOWN_FUNCTION_TOP_N"

    def __str__(self) -> str:
        return str(self.value)
