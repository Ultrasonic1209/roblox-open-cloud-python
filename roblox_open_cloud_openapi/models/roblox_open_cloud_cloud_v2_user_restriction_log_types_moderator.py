from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator_types_game_server_script import (
        RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript,
    )


T = TypeVar("T", bound="RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator")


@_attrs_define
class RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator:
    """An entity capturing the author of a state change.

    Attributes:
        roblox_user (str | Unset): A moderator identified by the User resource.
        game_server_script (RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript | Unset):
            Represents a user-written Lua script executed on game server.
    """

    roblox_user: str | Unset = UNSET
    game_server_script: RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        roblox_user = self.roblox_user

        game_server_script: dict[str, Any] | Unset = UNSET
        if not isinstance(self.game_server_script, Unset):
            game_server_script = self.game_server_script.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if roblox_user is not UNSET:
            field_dict["robloxUser"] = roblox_user
        if game_server_script is not UNSET:
            field_dict["gameServerScript"] = game_server_script

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator_types_game_server_script import (
            RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript,  # noqa: PLC0415
        )

        d = dict(src_dict)
        roblox_user = d.pop("robloxUser", UNSET)

        _game_server_script = d.pop("gameServerScript", UNSET)
        game_server_script: RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript | Unset
        if isinstance(_game_server_script, Unset):
            game_server_script = UNSET
        else:
            game_server_script = RobloxOpenCloudCloudV2UserRestrictionLogTypesModeratorTypesGameServerScript.from_dict(
                _game_server_script
            )

        roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator = cls(
            roblox_user=roblox_user,
            game_server_script=game_server_script,
        )

        return roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator
