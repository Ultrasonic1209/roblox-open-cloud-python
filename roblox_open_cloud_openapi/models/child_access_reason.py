from enum import StrEnum


class ChildAccessReason(StrEnum):
    HASPERMISSIONREASONUNSPECIFIED = "HasPermissionReasonUnspecified"
    INVALID = "Invalid"
    NOPERMISSION = "NoPermission"
    OPENUSE = "OpenUse"
    SAMECREATOR = "SameCreator"
    SHARED = "Shared"

    def __str__(self) -> str:
        return str(self.value)
