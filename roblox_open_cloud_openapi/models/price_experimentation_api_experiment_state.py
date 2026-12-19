from enum import StrEnum


class PriceExperimentationApiExperimentState(StrEnum):
    ANALYZING = "Analyzing"
    CANCELLED = "Cancelled"
    COMPLETED = "Completed"
    CREATED = "Created"
    FAILED = "Failed"
    HOLDOUTCOMPLETED = "HoldoutCompleted"
    HOLDOUTCOMPLETING = "HoldoutCompleting"
    HOLDOUTRUNNING = "HoldoutRunning"
    INVALID = "Invalid"
    PRICEREVERTED = "PriceReverted"
    PRICEREVERTINGWITHCOMPLETION = "PriceRevertingWithCompletion"
    RESULTSREADY = "ResultsReady"
    RUNNING = "Running"

    def __str__(self) -> str:
        return str(self.value)
