from enum import StrEnum


class DeveloperSubscriptionsApiFailureReason(StrEnum):
    CANNOTCHANGEAPPSTORENAME = "cannotChangeAppStoreName"
    CREATIONLIMITEXCEEDED = "creationLimitExceeded"
    EXPERIENCEAPPSTORENAMEALREADYTAKEN = "experienceAppStoreNameAlreadyTaken"
    FIATPRICECHANGENOTSUPPORTED = "fiatPriceChangeNotSupported"
    FILETOOLARGE = "fileTooLarge"
    IMAGEUPLOADERROR = "imageUploadError"
    INTERNALERROR = "internalError"
    INVALID = "invalid"
    INVALIDINPUT = "invalidInput"
    INVALIDPRODUCT = "invalidProduct"
    INVALIDSHORTENEDNAME = "invalidShortenedName"
    NOTELIGIBLEFORDEVELOPERSUBSCRIPTIONS = "notEligibleForDeveloperSubscriptions"
    PENDINGPRODUCTUPDATE = "pendingProductUpdate"
    PRICECHANGECOOLDOWN = "priceChangeCooldown"
    PRODUCTCONTENTMODERATED = "productContentModerated"
    PRODUCTNAMEALREADYTAKEN = "productNameAlreadyTaken"
    PRODUCTNOTFOUND = "productNotFound"
    SHORTENEDNAMEALREADYCONFIRMED = "shortenedNameAlreadyConfirmed"
    SHORTENEDNAMEMODERATED = "shortenedNameModerated"
    SHORTENEDNAMETAKEN = "shortenedNameTaken"
    TOOMANYREQUESTS = "tooManyRequests"
    UNAUTHENTICATED = "unauthenticated"
    UNIVERSENOTFOUND = "universeNotFound"

    def __str__(self) -> str:
        return str(self.value)
