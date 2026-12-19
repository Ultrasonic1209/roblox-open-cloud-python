from enum import StrEnum


class GiftingTradingStatus(StrEnum):
    ACKNOWLEDGED = "Acknowledged"
    REACKNOWLEDGE = "Reacknowledge"
    UNACKNOWLEDGED = "Unacknowledged"
    WARNNEEDSMOREAPICALLS = "WarnNeedsMoreApiCalls"
    WARNUNACKEDUPDATES = "WarnUnackedUpdates"

    def __str__(self) -> str:
        return str(self.value)
