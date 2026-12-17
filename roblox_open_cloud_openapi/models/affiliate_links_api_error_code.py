from enum import StrEnum


class AffiliateLinksApiErrorCode(StrEnum):
    DUPLICATEERROR = "DuplicateError"
    FORBIDDENGROUPACCESS = "ForbiddenGroupAccess"
    FORBIDDENUNIVERSEACCESS = "ForbiddenUniverseAccess"
    GROUPNOTFOUND = "GroupNotFound"
    INTERNALERROR = "InternalError"
    INVALIDARGUMENT = "InvalidArgument"
    INVALIDNAMEERROR = "InvalidNameError"
    INVALIDREQUEST = "InvalidRequest"
    INVALIDUNIVERSEID = "InvalidUniverseId"
    LINKNOTFOUND = "LinkNotFound"
    MISSINGARGUMENT = "MissingArgument"
    NOTAUTHENTICATED = "NotAuthenticated"
    OPERATIONNOTALLOWED = "OperationNotAllowed"
    REFERRALCODENOTAVAILABLE = "ReferralCodeNotAvailable"
    UNAUTHORIZEDGROUPACCESS = "UnauthorizedGroupAccess"
    UNAUTHORIZEDLINKACCESS = "UnauthorizedLinkAccess"
    UNAUTHORIZEDUNIVERSEACCESSBYGROUP = "UnauthorizedUniverseAccessByGroup"
    UNAUTHORIZEDUNIVERSEACCESSBYUSER = "UnauthorizedUniverseAccessByUser"
    UNAUTHORIZEDUSERACCESS = "UnauthorizedUserAccess"
    UNIQUECONSTRAINTERROR = "UniqueConstraintError"
    UPPERLIMITOFAFFILIATELINKSREACHED = "UpperLimitOfAffiliateLinksReached"

    def __str__(self) -> str:
        return str(self.value)
