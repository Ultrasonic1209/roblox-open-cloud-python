from enum import StrEnum


class RobloxGroupsClientDraftMetadataModelState(StrEnum):
    APPROVED = "Approved"
    ASSETREJECTED = "AssetRejected"
    INVALID = "Invalid"
    PENDINGREVIEW = "PendingReview"

    def __str__(self) -> str:
        return str(self.value)
