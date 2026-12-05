from enum import StrEnum


class AccessStatus(StrEnum):
    OPENUSE = "OpenUse"
    RESTRICTED = "Restricted"

    def __str__(self) -> str:
        return str(self.value)
