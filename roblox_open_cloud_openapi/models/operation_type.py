from enum import StrEnum


class OperationType(StrEnum):
    DEEPCOPY = "DeepCopy"

    def __str__(self) -> str:
        return str(self.value)
