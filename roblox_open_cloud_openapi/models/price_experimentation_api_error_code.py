from enum import StrEnum


class PriceExperimentationApiErrorCode(StrEnum):
    ALREADYEXISTS = "AlreadyExists"
    BADREQUEST = "BadRequest"
    BLOCKED = "Blocked"
    FAILEDPRECONDITION = "FailedPrecondition"
    INELIGIBLEUNIVERSE = "IneligibleUniverse"
    INTERNAL = "Internal"
    INVALID = "Invalid"
    INVALIDDEFAULTPRICEINROBUX = "InvalidDefaultPriceInRobux"
    INVALIDEXPERIMENTSTATE = "InvalidExperimentState"
    INVALIDPRODUCTTYPE = "InvalidProductType"
    INVALIDUNIVERSEID = "InvalidUniverseId"
    NOTAUTHENTICATED = "NotAuthenticated"
    NOTFOUND = "NotFound"
    PRICEOPTIMIZATIONDISABLED = "PriceOptimizationDisabled"
    UNAUTHORIZEDUNIVERSEACCESS = "UnauthorizedUniverseAccess"

    def __str__(self) -> str:
        return str(self.value)
