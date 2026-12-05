from enum import StrEnum


class CreatorAssetToolingApiErrorCode(StrEnum):
    ASSETNAMEMODERATED = "AssetNameModerated"
    ASSETNOTFOUND = "AssetNotFound"
    ASSETTYPENOTENABLED = "AssetTypeNotEnabled"
    BASEWRAPPRESENT = "BaseWrapPresent"
    INVALIDREQUEST = "InvalidRequest"
    MATERIALVARIANTPRESENT = "MaterialVariantPresent"
    NOTALLOWEDTOPUBLISHSOURCEASSET = "NotAllowedToPublishSourceAsset"
    NOTAUTHORIZEDFOROPERATION = "NotAuthorizedForOperation"
    NOTENROLLEDINASSETPRIVACY = "NotEnrolledInAssetPrivacy"
    OPERATIONALREADYINPROGRESS = "OperationAlreadyInProgress"
    UNABLETODEEPCOPYALLEXPECTEDDEPENDENCIES = "UnableToDeepCopyAllExpectedDependencies"
    UNKNOWNERROR = "UnknownError"

    def __str__(self) -> str:
        return str(self.value)
