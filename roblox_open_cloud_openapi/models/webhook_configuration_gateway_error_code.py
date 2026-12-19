from enum import StrEnum


class WebhookConfigurationGatewayErrorCode(StrEnum):
    CONFLICT = "Conflict"
    GROUPNOTFOUND = "GroupNotFound"
    INTERNALERROR = "InternalError"
    INVALIDARGUMENT = "InvalidArgument"
    INVALIDREQUEST = "InvalidRequest"
    MISSINGARGUMENT = "MissingArgument"
    PERMISSIONDENIED = "PermissionDenied"
    REQUESTLIMITEXCEEDED = "RequestLimitExceeded"
    RESOURCELIMITEXCEEDED = "ResourceLimitExceeded"
    RESOURCENOTFOUND = "ResourceNotFound"
    TARGETPERMISSIONDENIED = "TargetPermissionDenied"
    UNAUTHORIZEDACCESS = "UnauthorizedAccess"
    UNAUTHORIZEDUSERACCESS = "UnauthorizedUserAccess"

    def __str__(self) -> str:
        return str(self.value)
