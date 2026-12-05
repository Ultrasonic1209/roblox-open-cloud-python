from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_api_user_role_response_color import RobloxGroupsApiUserRoleResponseColor
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiUserRoleResponse")


@_attrs_define
class RobloxGroupsApiUserRoleResponse:
    """A role of a member in a group.

    Attributes:
        id (int | Unset): The ID of the role.
        name (str | Unset): The name of the role.
        rank (int | Unset): The rank of the role, from 0 to 255.
        color (RobloxGroupsApiUserRoleResponseColor | Unset): The color of the role. ['Invalid' = 0, 'Blue' = 1, 'Green'
            = 2, 'Purple' = 3, 'Yellow' = 4, 'Orange' = 5, 'Red' = 6, 'Magenta' = 7, 'Teal' = 8, 'Turquoise' = 9, 'Rust' =
            10, 'Pistachio' = 11, 'Midnight' = 12, 'Lavender' = 13, 'Pink' = 14, 'Crimson' = 15, 'Plum' = 16]
        is_private (bool | Unset): Whether the role is private. Only members with permission can view a private role.
            Returned only when the role is private. Otherwise the field is absent.
    """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    rank: int | Unset = UNSET
    color: RobloxGroupsApiUserRoleResponseColor | Unset = UNSET
    is_private: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        rank = self.rank

        color: int | Unset = UNSET
        if not isinstance(self.color, Unset):
            color = self.color.value

        is_private = self.is_private

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if rank is not UNSET:
            field_dict["rank"] = rank
        if color is not UNSET:
            field_dict["color"] = color
        if is_private is not UNSET:
            field_dict["isPrivate"] = is_private

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        rank = d.pop("rank", UNSET)

        _color = d.pop("color", UNSET)
        color: RobloxGroupsApiUserRoleResponseColor | Unset
        if isinstance(_color, Unset):
            color = UNSET
        else:
            color = RobloxGroupsApiUserRoleResponseColor(_color)

        is_private = d.pop("isPrivate", UNSET)

        roblox_groups_api_user_role_response = cls(
            id=id,
            name=name,
            rank=rank,
            color=color,
            is_private=is_private,
        )

        return roblox_groups_api_user_role_response
