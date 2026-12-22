from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_tier_enum import CreatorTierEnum

T = TypeVar("T", bound="GetUniverseCreatorEligibilityResponse")


@_attrs_define
class GetUniverseCreatorEligibilityResponse:
    """Response for getting a universe creator's eligibility.

    Attributes:
        creator_tier (CreatorTierEnum): Publish permission tier derived from <seealso
            cref="T:CoreContentApi.Models.Enums.CreatorEligibilityEnum" /> requirements fulfilled by the Creator.
    """

    creator_tier: CreatorTierEnum

    def to_dict(self) -> dict[str, Any]:
        creator_tier = self.creator_tier.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorTier": creator_tier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        creator_tier = CreatorTierEnum(d.pop("creatorTier"))

        get_universe_creator_eligibility_response = cls(
            creator_tier=creator_tier,
        )

        return get_universe_creator_eligibility_response
