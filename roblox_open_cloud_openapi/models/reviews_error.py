from enum import StrEnum


class ReviewsError(StrEnum):
    ALREADYEXISTS = "AlreadyExists"
    DOESNOTEXIST = "DoesNotExist"
    EXPORTLIMITEXCEEDED = "ExportLimitExceeded"
    FORBIDDEN = "Forbidden"
    INAPPROPRIATECONTENT = "InappropriateContent"
    INTERNALERROR = "InternalError"
    INVALID = "Invalid"
    INVALIDPARAMETERS = "InvalidParameters"
    NOTFOUND = "NotFound"
    PERMISSIONSCHECKUNSUCCESSFUL = "PermissionsCheckUnsuccessful"
    TOOMANYREQUESTS = "TooManyRequests"
    UNAUTHORIZED = "Unauthorized"

    def __str__(self) -> str:
        return str(self.value)
