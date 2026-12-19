from enum import StrEnum


class FiatPaidAccessServiceRobloxGlobalEntitiesV1EntityType(StrEnum):
    ADACCOUNT = "AdAccount"
    ANY = "Any"
    ARRAKISRELATIONSHIP = "ArrakisRelationship"
    ASSET = "Asset"
    ASSETACCESSCATEGORY = "AssetAccessCategory"
    ASSETHASH = "AssetHash"
    ASSETTYPE = "AssetType"
    BUNDLE = "Bundle"
    COMMUNICATIONSPLATFORMMESSAGE = "CommunicationsPlatformMessage"
    COMPOSITEACCESS = "CompositeAccess"
    GROUP = "Group"
    GROUPCHANNEL = "GroupChannel"
    INVALID = "Invalid"
    ORGANIZATION = "Organization"
    PLACE = "Place"
    ROLESET = "Roleset"
    TAXINFO = "TaxInfo"
    TEAM = "Team"
    UNIVERSE = "Universe"
    USER = "User"
    USEREXPERIENCEDATA = "UserExperienceData"
    USERKEY = "UserKey"

    def __str__(self) -> str:
        return str(self.value)
