from enum import IntEnum


class TargetOneofCase(IntEnum):
    NONE = 0
    FEEDBACK_TARGET = 1

    def __str__(self) -> str:
        return str(self.value)
