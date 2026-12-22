from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_tier_enum import CreatorTierEnum

T = TypeVar("T", bound="CreatorReach")


@_attrs_define
class CreatorReach:
    """
    Attributes:
        creator_tier (CreatorTierEnum): Publish permission tier derived from <seealso
            cref="T:CoreContentApi.Models.Enums.CreatorEligibilityEnum" /> requirements fulfilled by the Creator.
        is_group_owned (bool):
        is_creator (bool):
        can_manage (bool):
    """

    creator_tier: CreatorTierEnum
    is_group_owned: bool
    is_creator: bool
    can_manage: bool

    def to_dict(self) -> dict[str, Any]:
        creator_tier = self.creator_tier.value

        is_group_owned = self.is_group_owned

        is_creator = self.is_creator

        can_manage = self.can_manage

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorTier": creator_tier,
                "isGroupOwned": is_group_owned,
                "isCreator": is_creator,
                "canManage": can_manage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        creator_tier = CreatorTierEnum(d.pop("creatorTier"))

        is_group_owned = d.pop("isGroupOwned")

        is_creator = d.pop("isCreator")

        can_manage = d.pop("canManage")

        creator_reach = cls(
            creator_tier=creator_tier,
            is_group_owned=is_group_owned,
            is_creator=is_creator,
            can_manage=can_manage,
        )

        return creator_reach
