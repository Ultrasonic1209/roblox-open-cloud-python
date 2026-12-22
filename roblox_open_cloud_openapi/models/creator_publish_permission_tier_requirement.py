from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_tier_enum import CreatorTierEnum

T = TypeVar("T", bound="CreatorPublishPermissionTierRequirement")


@_attrs_define
class CreatorPublishPermissionTierRequirement:
    """Whether one requirement applies to one publish-permission tier.

    Attributes:
        tier (CreatorTierEnum): Publish permission tier derived from <seealso
            cref="T:CoreContentApi.Models.Enums.CreatorEligibilityEnum" /> requirements fulfilled by the Creator.
        is_required (bool): Whether the requirement is required for the column.
    """

    tier: CreatorTierEnum
    is_required: bool

    def to_dict(self) -> dict[str, Any]:
        tier = self.tier.value

        is_required = self.is_required

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tier": tier,
                "isRequired": is_required,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tier = CreatorTierEnum(d.pop("tier"))

        is_required = d.pop("isRequired")

        creator_publish_permission_tier_requirement = cls(
            tier=tier,
            is_required=is_required,
        )

        return creator_publish_permission_tier_requirement
