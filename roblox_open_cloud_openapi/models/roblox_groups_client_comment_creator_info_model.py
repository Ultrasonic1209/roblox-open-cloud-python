from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientCommentCreatorInfoModel")


@_attrs_define
class RobloxGroupsClientCommentCreatorInfoModel:
    """
    Attributes:
        display_name (str | Unset):
        group_role_name (str | Unset):
        has_verified_badge (bool | Unset):
    """

    display_name: str | Unset = UNSET
    group_role_name: str | Unset = UNSET
    has_verified_badge: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        group_role_name = self.group_role_name

        has_verified_badge = self.has_verified_badge

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if group_role_name is not UNSET:
            field_dict["groupRoleName"] = group_role_name
        if has_verified_badge is not UNSET:
            field_dict["hasVerifiedBadge"] = has_verified_badge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        group_role_name = d.pop("groupRoleName", UNSET)

        has_verified_badge = d.pop("hasVerifiedBadge", UNSET)

        roblox_groups_client_comment_creator_info_model = cls(
            display_name=display_name,
            group_role_name=group_role_name,
            has_verified_badge=has_verified_badge,
        )

        return roblox_groups_client_comment_creator_info_model
