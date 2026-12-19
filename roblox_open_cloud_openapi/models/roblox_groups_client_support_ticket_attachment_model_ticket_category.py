from enum import StrEnum


class RobloxGroupsClientSupportTicketAttachmentModelTicketCategory(StrEnum):
    BUGREPORT = "BugReport"
    DATARESTOREREQUEST = "DataRestoreRequest"
    INVALID = "Invalid"
    OTHER = "Other"
    PURCHASINGISSUE = "PurchasingIssue"

    def __str__(self) -> str:
        return str(self.value)
