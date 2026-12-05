from enum import StrEnum


class RequirementCheck(StrEnum):
    ASSETCONFIG = "AssetConfig"
    INVALID = "Invalid"
    OPENUSE = "OpenUse"
    PRICING = "Pricing"
    PUBLISHING = "Publishing"
    ROLES = "Roles"
    SELLERONBOARDING = "SellerOnboarding"
    SHARING = "Sharing"

    def __str__(self) -> str:
        return str(self.value)
