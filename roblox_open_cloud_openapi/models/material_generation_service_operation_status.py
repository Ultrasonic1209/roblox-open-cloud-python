from enum import StrEnum


class MaterialGenerationServiceOperationStatus(StrEnum):
    COMPLETE = "Complete"
    FAILED = "Failed"
    PENDING = "Pending"

    def __str__(self) -> str:
        return str(self.value)
