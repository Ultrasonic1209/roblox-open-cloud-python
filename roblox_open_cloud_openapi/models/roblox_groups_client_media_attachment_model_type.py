from enum import StrEnum


class RobloxGroupsClientMediaAttachmentModelType(StrEnum):
    CUSTOMFORM = "CustomForm"
    MEDIA = "Media"
    SUPPORTTICKET = "SupportTicket"

    def __str__(self) -> str:
        return str(self.value)
