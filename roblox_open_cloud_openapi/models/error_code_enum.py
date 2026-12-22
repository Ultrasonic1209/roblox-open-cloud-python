from enum import StrEnum


class ErrorCodeEnum(StrEnum):
    FEATUREDISABLED = "FeatureDisabled"
    INTERNALERROR = "InternalError"
    INVALIDREQUEST = "InvalidRequest"
    NOTAUTHENTICATED = "NotAuthenticated"
    TOOMANYUNIVERSES = "TooManyUniverses"
    UNAUTHORIZEDUSERACCESS = "UnauthorizedUserAccess"
    UNIVERSENOTFOUND = "UniverseNotFound"

    def __str__(self) -> str:
        return str(self.value)
