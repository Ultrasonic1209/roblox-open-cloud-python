from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiModelsRequestCreateRoleSetRequest")


@_attrs_define
class RobloxGroupsApiModelsRequestCreateRoleSetRequest:
    """A role to create.

    Attributes:
        name (str | Unset): The name of the role. Required. It must be unique in the group.
        description (str | Unset): Deprecated. The description of the role. Responses may return it empty, and updates
            may be ignored.
        rank (int | Unset): The rank of the role, from 1 to 255. Experiences can read it with GetRankInGroup. It does
            not set the position of the role in the role list.
        using_group_funds (bool | Unset): Ignored. Creating a role is free.
        is_private (bool | Unset): Optional. When true, only members with permission to see private roles can see the
            role.
            Defaults to false. Requires permission to manage roles.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    rank: int | Unset = UNSET
    using_group_funds: bool | Unset = UNSET
    is_private: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        rank = self.rank

        using_group_funds = self.using_group_funds

        is_private = self.is_private

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if rank is not UNSET:
            field_dict["rank"] = rank
        if using_group_funds is not UNSET:
            field_dict["usingGroupFunds"] = using_group_funds
        if is_private is not UNSET:
            field_dict["isPrivate"] = is_private

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        rank = d.pop("rank", UNSET)

        using_group_funds = d.pop("usingGroupFunds", UNSET)

        is_private = d.pop("isPrivate", UNSET)

        roblox_groups_api_models_request_create_role_set_request = cls(
            name=name,
            description=description,
            rank=rank,
            using_group_funds=using_group_funds,
            is_private=is_private,
        )

        return roblox_groups_api_models_request_create_role_set_request
