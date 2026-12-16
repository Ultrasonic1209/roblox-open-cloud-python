from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.private_server_group_response import PrivateServerGroupResponse
    from ..models.skinny_user_response import SkinnyUserResponse


T = TypeVar("T", bound="PrivateServerPermissionsResponse")


@_attrs_define
class PrivateServerPermissionsResponse:
    """Response model for private server permissions.

    Attributes:
        clan_allowed (bool | Unset):
        enemy_clan_id (int | None | Unset):
        friends_allowed (bool | Unset):
        users (list[SkinnyUserResponse] | None | Unset): Minimal user representation to return in this service.
            Using a simple shape to avoid pulling large dependencies.
        groups (list[PrivateServerGroupResponse] | None | Unset): The groups the server is shared with.
        available_groups (list[PrivateServerGroupResponse] | None | Unset): The groups the owner can share the server
            with, whether or not they are shared yet.
            Empty when the owner can't share with any group.
    """

    clan_allowed: bool | Unset = UNSET
    enemy_clan_id: int | None | Unset = UNSET
    friends_allowed: bool | Unset = UNSET
    users: list[SkinnyUserResponse] | None | Unset = UNSET
    groups: list[PrivateServerGroupResponse] | None | Unset = UNSET
    available_groups: list[PrivateServerGroupResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        clan_allowed = self.clan_allowed

        enemy_clan_id: int | None | Unset
        if isinstance(self.enemy_clan_id, Unset):
            enemy_clan_id = UNSET
        else:
            enemy_clan_id = self.enemy_clan_id

        friends_allowed = self.friends_allowed

        users: list[dict[str, Any]] | None | Unset
        if isinstance(self.users, Unset):
            users = UNSET
        elif isinstance(self.users, list):
            users = []
            for users_type_0_item_data in self.users:
                users_type_0_item = users_type_0_item_data.to_dict()
                users.append(users_type_0_item)

        else:
            users = self.users

        groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = []
            for groups_type_0_item_data in self.groups:
                groups_type_0_item = groups_type_0_item_data.to_dict()
                groups.append(groups_type_0_item)

        else:
            groups = self.groups

        available_groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.available_groups, Unset):
            available_groups = UNSET
        elif isinstance(self.available_groups, list):
            available_groups = []
            for available_groups_type_0_item_data in self.available_groups:
                available_groups_type_0_item = available_groups_type_0_item_data.to_dict()
                available_groups.append(available_groups_type_0_item)

        else:
            available_groups = self.available_groups

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if clan_allowed is not UNSET:
            field_dict["clanAllowed"] = clan_allowed
        if enemy_clan_id is not UNSET:
            field_dict["enemyClanId"] = enemy_clan_id
        if friends_allowed is not UNSET:
            field_dict["friendsAllowed"] = friends_allowed
        if users is not UNSET:
            field_dict["users"] = users
        if groups is not UNSET:
            field_dict["groups"] = groups
        if available_groups is not UNSET:
            field_dict["availableGroups"] = available_groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_server_group_response import PrivateServerGroupResponse  # noqa: PLC0415
        from ..models.skinny_user_response import SkinnyUserResponse  # noqa: PLC0415

        d = dict(src_dict)
        clan_allowed = d.pop("clanAllowed", UNSET)

        def _parse_enemy_clan_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        enemy_clan_id = _parse_enemy_clan_id(d.pop("enemyClanId", UNSET))

        friends_allowed = d.pop("friendsAllowed", UNSET)

        def _parse_users(data: object) -> list[SkinnyUserResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                users_type_0 = []
                _users_type_0 = data
                for users_type_0_item_data in _users_type_0:
                    users_type_0_item = SkinnyUserResponse.from_dict(users_type_0_item_data)

                    users_type_0.append(users_type_0_item)

                return users_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SkinnyUserResponse] | None | Unset, data)

        users = _parse_users(d.pop("users", UNSET))

        def _parse_groups(data: object) -> list[PrivateServerGroupResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = []
                _groups_type_0 = data
                for groups_type_0_item_data in _groups_type_0:
                    groups_type_0_item = PrivateServerGroupResponse.from_dict(groups_type_0_item_data)

                    groups_type_0.append(groups_type_0_item)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PrivateServerGroupResponse] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))

        def _parse_available_groups(data: object) -> list[PrivateServerGroupResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                available_groups_type_0 = []
                _available_groups_type_0 = data
                for available_groups_type_0_item_data in _available_groups_type_0:
                    available_groups_type_0_item = PrivateServerGroupResponse.from_dict(
                        available_groups_type_0_item_data
                    )

                    available_groups_type_0.append(available_groups_type_0_item)

                return available_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PrivateServerGroupResponse] | None | Unset, data)

        available_groups = _parse_available_groups(d.pop("availableGroups", UNSET))

        private_server_permissions_response = cls(
            clan_allowed=clan_allowed,
            enemy_clan_id=enemy_clan_id,
            friends_allowed=friends_allowed,
            users=users,
            groups=groups,
            available_groups=available_groups,
        )

        return private_server_permissions_response
