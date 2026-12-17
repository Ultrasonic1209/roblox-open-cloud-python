from enum import StrEnum


class Requirements(StrEnum):
    EMAIL = "Email"
    ID = "Id"
    MODERATIONSTATUS = "ModerationStatus"
    PAYABLE = "Payable"
    RESTRICTED = "Restricted"
    USERAGREEMENT = "UserAgreement"

    def __str__(self) -> str:
        return str(self.value)
