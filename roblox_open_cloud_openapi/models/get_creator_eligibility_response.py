from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.age_bracket_enum import AgeBracketEnum
from ..models.creator_eligibility_enum import CreatorEligibilityEnum
from ..models.creator_eligibility_warning_enum import CreatorEligibilityWarningEnum
from ..models.creator_tier_enum import CreatorTierEnum

if TYPE_CHECKING:
    from ..models.get_creator_eligibility_response_warning_metadata import GetCreatorEligibilityResponseWarningMetadata


T = TypeVar("T", bound="GetCreatorEligibilityResponse")


@_attrs_define
class GetCreatorEligibilityResponse:
    """Response for getting a single creator's eligibility.

    Attributes:
        creator_eligibility (list[CreatorEligibilityEnum]): The creator eligibility result.
        creator_tier (CreatorTierEnum): Publish permission tier derived from <seealso
            cref="T:CoreContentApi.Models.Enums.CreatorEligibilityEnum" /> requirements fulfilled by the Creator.
        age_bracket (AgeBracketEnum): Age bracket derived from request context age for the authenticated subject.
        warnings (list[CreatorEligibilityWarningEnum]): List of warnings that could disqualify in the future - to be
            shown as alert
        warning_metadata (GetCreatorEligibilityResponseWarningMetadata): Warning metadata - arbitrary string - value
            pairs
        allowlist_tier (list[CreatorTierEnum]): Allowlist tiers
        everyone_tier_without_subscription (bool): AMP `CoreContentEveryoneTierWithoutSubscription`, excluding creators
            whose active subscription
            already waives the publish fee.
        country_code (str): Country code string from AMP `CoreContentCountryCode` when present; otherwise empty.
    """

    creator_eligibility: list[CreatorEligibilityEnum]
    creator_tier: CreatorTierEnum
    age_bracket: AgeBracketEnum
    warnings: list[CreatorEligibilityWarningEnum]
    warning_metadata: GetCreatorEligibilityResponseWarningMetadata
    allowlist_tier: list[CreatorTierEnum]
    everyone_tier_without_subscription: bool
    country_code: str

    def to_dict(self) -> dict[str, Any]:
        creator_eligibility = []
        for creator_eligibility_item_data in self.creator_eligibility:
            creator_eligibility_item = creator_eligibility_item_data.value
            creator_eligibility.append(creator_eligibility_item)

        creator_tier = self.creator_tier.value

        age_bracket = self.age_bracket.value

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.value
            warnings.append(warnings_item)

        warning_metadata = self.warning_metadata.to_dict()

        allowlist_tier = []
        for allowlist_tier_item_data in self.allowlist_tier:
            allowlist_tier_item = allowlist_tier_item_data.value
            allowlist_tier.append(allowlist_tier_item)

        everyone_tier_without_subscription = self.everyone_tier_without_subscription

        country_code = self.country_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorEligibility": creator_eligibility,
                "creatorTier": creator_tier,
                "ageBracket": age_bracket,
                "warnings": warnings,
                "warningMetadata": warning_metadata,
                "allowlistTier": allowlist_tier,
                "everyoneTierWithoutSubscription": everyone_tier_without_subscription,
                "countryCode": country_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_creator_eligibility_response_warning_metadata import (
            GetCreatorEligibilityResponseWarningMetadata,  # noqa: PLC0415
        )

        d = dict(src_dict)
        creator_eligibility = []
        _creator_eligibility = d.pop("creatorEligibility")
        for creator_eligibility_item_data in _creator_eligibility:
            creator_eligibility_item = CreatorEligibilityEnum(creator_eligibility_item_data)

            creator_eligibility.append(creator_eligibility_item)

        creator_tier = CreatorTierEnum(d.pop("creatorTier"))

        age_bracket = AgeBracketEnum(d.pop("ageBracket"))

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = CreatorEligibilityWarningEnum(warnings_item_data)

            warnings.append(warnings_item)

        warning_metadata = GetCreatorEligibilityResponseWarningMetadata.from_dict(d.pop("warningMetadata"))

        allowlist_tier = []
        _allowlist_tier = d.pop("allowlistTier")
        for allowlist_tier_item_data in _allowlist_tier:
            allowlist_tier_item = CreatorTierEnum(allowlist_tier_item_data)

            allowlist_tier.append(allowlist_tier_item)

        everyone_tier_without_subscription = d.pop("everyoneTierWithoutSubscription")

        country_code = d.pop("countryCode")

        get_creator_eligibility_response = cls(
            creator_eligibility=creator_eligibility,
            creator_tier=creator_tier,
            age_bracket=age_bracket,
            warnings=warnings,
            warning_metadata=warning_metadata,
            allowlist_tier=allowlist_tier,
            everyone_tier_without_subscription=everyone_tier_without_subscription,
            country_code=country_code,
        )

        return get_creator_eligibility_response
