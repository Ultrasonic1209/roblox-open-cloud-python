from enum import StrEnum


class CoreContentTransactionApiErrorCodeEnum(StrEnum):
    ALREADYPAID = "AlreadyPaid"
    FEATUREDISABLED = "FeatureDisabled"
    INSUFFICIENTFUNDS = "InsufficientFunds"
    INTERNALERROR = "InternalError"
    NOTAUTHENTICATED = "NotAuthenticated"
    NOTUNIVERSECREATOR = "NotUniverseCreator"
    PARTIALREFUNDCONFLICT = "PartialRefundConflict"
    PENDINGTRANSACTIONCONFLICT = "PendingTransactionConflict"
    PENDINGTRANSACTIONDOESNOTEXIST = "PendingTransactionDoesNotExist"
    PENDINGTRANSACTIONNOTELIGIBLEYET = "PendingTransactionNotEligibleYet"
    PENDINGTRANSACTIONNOTSTALE = "PendingTransactionNotStale"
    REFUNDABLETRANSACTIONDOESNOTEXIST = "RefundableTransactionDoesNotExist"
    REFUNDABLETRANSACTIONNOTFOUND = "RefundableTransactionNotFound"
    REFUNDALREADYPROCESSED = "RefundAlreadyProcessed"
    REFUNDNOTELIGIBLEYET = "RefundNotEligibleYet"
    TRANSACTIONNOTFOUND = "TransactionNotFound"
    UNAUTHORIZEDUSERACCESS = "UnauthorizedUserAccess"
    UNIVERSENOTFOUND = "UniverseNotFound"
    UPSTREAMDEPENDENCYFAILURE = "UpstreamDependencyFailure"

    def __str__(self) -> str:
        return str(self.value)
