from enum import StrEnum


class DeveloperSubscriptionsAnalyticsMetric(StrEnum):
    DEVELOPERSUBSCRIPTIONCANCELLATIONS = "DeveloperSubscriptionCancellations"
    DEVELOPERSUBSCRIPTIONREVENUE = "DeveloperSubscriptionRevenue"
    DEVELOPERSUBSCRIPTIONSALES = "DeveloperSubscriptionSales"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
