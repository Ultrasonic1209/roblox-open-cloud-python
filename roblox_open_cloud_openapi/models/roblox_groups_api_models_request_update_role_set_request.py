from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiModelsRequestUpdateRoleSetRequest")


@_attrs_define
class RobloxGroupsApiModelsRequestUpdateRoleSetRequest:
    """The new values of a role.

    Attributes:
        name (str | Unset): The name of the role. Required on every call, even when it does not change. It must be
            unique in the group.
        description (str | Unset): Deprecated. The description of the role. Responses may return it empty, and updates
            may be ignored. When updates are not ignored, leaving it out clears the description.
        rank (int | Unset): The rank of the role, from 1 to 255. Required on every call, even when it does not change.
            Experiences can read it with GetRankInGroup. It does not change the position of the role in the role list.
        color (int | Unset): Optional. The color of the role, as a number from 0 to 16. When omitted, the color does not
            change.
            The base Member role can only use 0.
        is_private (bool | Unset): Optional. When set, changes whether only members with permission to see private roles
            can see the role.
            Requires permission to manage roles. The base Member role cannot be private.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    rank: int | Unset = UNSET
    color: int | Unset = UNSET
    is_private: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        rank = self.rank

        color = self.color

        is_private = self.is_private

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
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
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        rank = d.pop("rank", UNSET)

        color = d.pop("color", UNSET)

        is_private = d.pop("isPrivate", UNSET)

        roblox_groups_api_models_request_update_role_set_request = cls(
            name=name,
            description=description,
            rank=rank,
            color=color,
            is_private=is_private,
        )

        return roblox_groups_api_models_request_update_role_set_request
