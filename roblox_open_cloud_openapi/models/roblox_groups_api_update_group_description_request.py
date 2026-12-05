from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiUpdateGroupDescriptionRequest")


@_attrs_define
class RobloxGroupsApiUpdateGroupDescriptionRequest:
    """The new description of a group.

    Attributes:
        description (str | Unset): The new description of the group. It is required. A description that is too long gets
            an error.
    """

    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        roblox_groups_api_update_group_description_request = cls(
            description=description,
        )

        return roblox_groups_api_update_group_description_request
