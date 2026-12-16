from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_types_game_join_restriction import (
        RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction,
    )


T = TypeVar("T", bound="RobloxOpenCloudCloudV2UserRestriction")


@_attrs_define
class RobloxOpenCloudCloudV2UserRestriction:
    """Represents a restriction on a user.

    Attributes:
        path (str | Unset): The resource path of the user restriction.

            Formats:
            * `universes/{universe_id}/user-restrictions/{user_restriction_id}`
            * `universes/{universe_id}/places/{place_id}/user-restrictions/{user_restriction_id}`
        update_time (datetime.datetime | Unset): The timestamp when the user restriction was last updated.
        user (str | Unset): The affected user.
        game_join_restriction (RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction | Unset): A restriction
            means the affected user will not be able to join the parent
            universe or place, and will be kicked if currently joined.
    """

    path: str | Unset = UNSET
    update_time: datetime.datetime | Unset = UNSET
    user: str | Unset = UNSET
    game_join_restriction: RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        update_time: str | Unset = UNSET
        if not isinstance(self.update_time, Unset):
            update_time = self.update_time.isoformat()

        user = self.user

        game_join_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.game_join_restriction, Unset):
            game_join_restriction = self.game_join_restriction.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if update_time is not UNSET:
            field_dict["updateTime"] = update_time
        if user is not UNSET:
            field_dict["user"] = user
        if game_join_restriction is not UNSET:
            field_dict["gameJoinRestriction"] = game_join_restriction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_types_game_join_restriction import (
            RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction,  # noqa: PLC0415
        )

        d = dict(src_dict)
        path = d.pop("path", UNSET)

        _update_time = d.pop("updateTime", UNSET)
        update_time: datetime.datetime | Unset
        if isinstance(_update_time, Unset):
            update_time = UNSET
        else:
            update_time = datetime.datetime.fromisoformat(_update_time)

        user = d.pop("user", UNSET)

        _game_join_restriction = d.pop("gameJoinRestriction", UNSET)
        game_join_restriction: RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction | Unset
        if isinstance(_game_join_restriction, Unset):
            game_join_restriction = UNSET
        else:
            game_join_restriction = RobloxOpenCloudCloudV2UserRestrictionTypesGameJoinRestriction.from_dict(
                _game_join_restriction
            )

        roblox_open_cloud_cloud_v2_user_restriction = cls(
            path=path,
            update_time=update_time,
            user=user,
            game_join_restriction=game_join_restriction,
        )

        return roblox_open_cloud_cloud_v2_user_restriction
