from enum import StrEnum


class Restriction(StrEnum):
    AGEVERIFICATION = "AgeVerification"
    ASSETMODERATION = "AssetModeration"
    ASSETTYPE = "AssetType"
    AUDIODURATION = "AudioDuration"
    AUTHORIZATION = "Authorization"
    CHARGEBACKS = "Chargebacks"
    COMPOSITEASSETBROKENDEPENDENCIESLIMIT = "CompositeAssetBrokenDependenciesLimit"
    COMPOSITEASSETBROKENREFERENCEDASSETNOTFOUND = "CompositeAssetBrokenReferencedAssetNotFound"
    COMPOSITEASSETBROKENUNKNOWNPERMISSIONS = "CompositeAssetBrokenUnknownPermissions"
    COMPOSITEASSETLATESTVERSIONUNVERIFIED = "CompositeAssetLatestVersionUnverified"
    COMPOSITEASSETREVERTEDTOUNEVALUATEDVERSION = "CompositeAssetRevertedToUnevaluatedVersion"
    COMPOSITEASSETSUBCOMPONENTSELIGIBILITYPENDING = "CompositeAssetSubcomponentsEligibilityPending"
    COMPOSITEASSETSUBCOMPONENTSRESTRICTED = "CompositeAssetSubcomponentsRestricted"
    INVALID = "Invalid"
    KILLSWITCH = "KillSwitch"
    MODERATION = "Moderation"
    MODERATIONHISTORY = "ModerationHistory"
    NOPUBLISHEDVERSION = "NoPublishedVersion"
    NOTORIGINALCREATOROFGROUPASSET = "NotOriginalCreatorOfGroupAsset"
    PACKAGES = "Packages"
    PRICEDASSET = "PricedAsset"
    QUOTA = "Quota"
    RIGHTSCLAIM = "RightsClaim"
    SAFETYSTATUS = "SafetyStatus"
    SELLERACCOUNTNOTONBOARDED = "SellerAccountNotOnboarded"
    SELLERACCOUNTRESTRICTED = "SellerAccountRestricted"
    SOCIALLINKCREATE = "SocialLinkCreate"
    SOCIALLINKVIEW = "SocialLinkView"
    TWOSTEPVERIFICATION = "TwoStepVerification"
    UNSUPPORTEDASSETOWNER = "UnsupportedAssetOwner"
    UNSUPPORTEDSELLERCOUNTRY = "UnsupportedSellerCountry"
    VERIFICATION = "Verification"

    def __str__(self) -> str:
        return str(self.value)
