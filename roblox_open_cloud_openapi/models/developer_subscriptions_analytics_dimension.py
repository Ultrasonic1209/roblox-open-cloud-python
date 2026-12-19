from enum import StrEnum


class DeveloperSubscriptionsAnalyticsDimension(StrEnum):
    DEVELOPERSUBSCRIPTIONPRODUCT = "DeveloperSubscriptionProduct"
    INVALID = "Invalid"
    PURCHASEPLATFORM = "PurchasePlatform"
    SUBSCRIPTIONTYPE = "SubscriptionType"

    def __str__(self) -> str:
        return str(self.value)
