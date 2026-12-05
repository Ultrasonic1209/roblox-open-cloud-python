from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiPermissionMetadataResponse")


@_attrs_define
class RobloxGroupsApiPermissionMetadataResponse:
    """The state of one permission for a role on an entity.

    Attributes:
        is_granted (bool | Unset): Whether the role has the permission on the entity. The role can get the permission
            directly on the entity or from the group.
            A deny on the entity overrides a grant from the group.
        is_granted_by_parent_scope (bool | Unset): Whether the role gets the permission from the group, which is the
            parent of the entity.
            It is always false when the entity is the group.
        can_edit (bool | Unset): Whether the caller can change this permission for the role on the entity.
    """

    is_granted: bool | Unset = UNSET
    is_granted_by_parent_scope: bool | Unset = UNSET
    can_edit: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_granted = self.is_granted

        is_granted_by_parent_scope = self.is_granted_by_parent_scope

        can_edit = self.can_edit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_granted is not UNSET:
            field_dict["isGranted"] = is_granted
        if is_granted_by_parent_scope is not UNSET:
            field_dict["isGrantedByParentScope"] = is_granted_by_parent_scope
        if can_edit is not UNSET:
            field_dict["canEdit"] = can_edit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_granted = d.pop("isGranted", UNSET)

        is_granted_by_parent_scope = d.pop("isGrantedByParentScope", UNSET)

        can_edit = d.pop("canEdit", UNSET)

        roblox_groups_api_permission_metadata_response = cls(
            is_granted=is_granted,
            is_granted_by_parent_scope=is_granted_by_parent_scope,
            can_edit=can_edit,
        )

        return roblox_groups_api_permission_metadata_response
