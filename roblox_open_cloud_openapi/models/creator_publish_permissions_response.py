from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.age_bracket_enum import AgeBracketEnum
from ..models.creator_tier_enum import CreatorTierEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_notice_key_enum_notice import CreatorNoticeKeyEnumNotice
    from ..models.creator_publish_permission_requirement import CreatorPublishPermissionRequirement


T = TypeVar("T", bound="CreatorPublishPermissionsResponse")


@_attrs_define
class CreatorPublishPermissionsResponse:
    """Semantic creator publish-permissions configuration and current creator state.

    Attributes:
        current_tier (CreatorTierEnum): Publish permission tier derived from <seealso
            cref="T:CoreContentApi.Models.Enums.CreatorEligibilityEnum" /> requirements fulfilled by the Creator.
        tier_order (list[CreatorTierEnum]): Publish-permission columns in display order.
        requirements (list[CreatorPublishPermissionRequirement]): Requirement rows for the creator's country matrix.
        age_bracket (AgeBracketEnum): Age bracket derived from request context age for the authenticated subject.
        country_code (str): Country code used to select the requirement matrix.
        notices (list[CreatorNoticeKeyEnumNotice]): Notices to surface as alerts or banners.
            Order: parent-link expiration, Plus eligibility, then current-tier allowlist.
        has_exempt_subscription (bool | Unset): Whether the creator has an active Plus subscription
            (CoreContentApi.Models.Enums.CreatorEligibilityEnum.HasActiveSubscription) that exempts them
            from the publish fee.
            Omitted from serialization when `false`.
    """

    current_tier: CreatorTierEnum
    tier_order: list[CreatorTierEnum]
    requirements: list[CreatorPublishPermissionRequirement]
    age_bracket: AgeBracketEnum
    country_code: str
    notices: list[CreatorNoticeKeyEnumNotice]
    has_exempt_subscription: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_tier = self.current_tier.value

        tier_order = []
        for tier_order_item_data in self.tier_order:
            tier_order_item = tier_order_item_data.value
            tier_order.append(tier_order_item)

        requirements = []
        for requirements_item_data in self.requirements:
            requirements_item = requirements_item_data.to_dict()
            requirements.append(requirements_item)

        age_bracket = self.age_bracket.value

        country_code = self.country_code

        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)

        has_exempt_subscription = self.has_exempt_subscription

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currentTier": current_tier,
                "tierOrder": tier_order,
                "requirements": requirements,
                "ageBracket": age_bracket,
                "countryCode": country_code,
                "notices": notices,
            }
        )
        if has_exempt_subscription is not UNSET:
            field_dict["hasExemptSubscription"] = has_exempt_subscription

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_notice_key_enum_notice import CreatorNoticeKeyEnumNotice  # noqa: PLC0415
        from ..models.creator_publish_permission_requirement import CreatorPublishPermissionRequirement  # noqa: PLC0415

        d = dict(src_dict)
        current_tier = CreatorTierEnum(d.pop("currentTier"))

        tier_order = []
        _tier_order = d.pop("tierOrder")
        for tier_order_item_data in _tier_order:
            tier_order_item = CreatorTierEnum(tier_order_item_data)

            tier_order.append(tier_order_item)

        requirements = []
        _requirements = d.pop("requirements")
        for requirements_item_data in _requirements:
            requirements_item = CreatorPublishPermissionRequirement.from_dict(requirements_item_data)

            requirements.append(requirements_item)

        age_bracket = AgeBracketEnum(d.pop("ageBracket"))

        country_code = d.pop("countryCode")

        notices = []
        _notices = d.pop("notices")
        for notices_item_data in _notices:
            notices_item = CreatorNoticeKeyEnumNotice.from_dict(notices_item_data)

            notices.append(notices_item)

        has_exempt_subscription = d.pop("hasExemptSubscription", UNSET)

        creator_publish_permissions_response = cls(
            current_tier=current_tier,
            tier_order=tier_order,
            requirements=requirements,
            age_bracket=age_bracket,
            country_code=country_code,
            notices=notices,
            has_exempt_subscription=has_exempt_subscription,
        )

        return creator_publish_permissions_response
