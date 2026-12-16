from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type_types_game_join_restriction import (
        RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction,
    )


T = TypeVar("T", bound="RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType")


@_attrs_define
class RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType:
    """The type of restriction.

    Attributes:
        game_join_restriction (RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction |
            Unset): Represents game join restriction.
    """

    game_join_restriction: (
        RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction | Unset
    ) = UNSET

    def to_dict(self) -> dict[str, Any]:
        game_join_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.game_join_restriction, Unset):
            game_join_restriction = self.game_join_restriction.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if game_join_restriction is not UNSET:
            field_dict["gameJoinRestriction"] = game_join_restriction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type_types_game_join_restriction import (
            RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _game_join_restriction = d.pop("gameJoinRestriction", UNSET)
        game_join_restriction: (
            RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction | Unset
        )
        if isinstance(_game_join_restriction, Unset):
            game_join_restriction = UNSET
        else:
            game_join_restriction = (
                RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction.from_dict(
                    _game_join_restriction
                )
            )

        roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type = cls(
            game_join_restriction=game_join_restriction,
        )

        return roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type
