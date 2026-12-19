from enum import StrEnum


class RobloxGroupsClientSupportTicketAttachmentModelStatus(StrEnum):
    CANTFIX = "CantFix"
    FIXED = "Fixed"
    INVALID = "Invalid"
    NEEDSINFO = "NeedsInfo"
    OPEN = "Open"
    ROBLOXISSUE = "RobloxIssue"
    WONTFIX = "WontFix"

    def __str__(self) -> str:
        return str(self.value)
