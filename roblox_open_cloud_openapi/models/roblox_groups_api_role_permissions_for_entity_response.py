from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_role_permissions_for_entity_response_permissions import (
        RobloxGroupsApiRolePermissionsForEntityResponsePermissions,
    )


T = TypeVar("T", bound="RobloxGroupsApiRolePermissionsForEntityResponse")


@_attrs_define
class RobloxGroupsApiRolePermissionsForEntityResponse:
    """The permissions of a role on an entity.

    Attributes:
        permissions (RobloxGroupsApiRolePermissionsForEntityResponsePermissions | Unset): The permissions of the role on
            the entity. Each key is the internal name of a permission. Each value is the state of that permission for the
            role.
            The set of keys can grow over time.
    """

    permissions: RobloxGroupsApiRolePermissionsForEntityResponsePermissions | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_role_permissions_for_entity_response_permissions import (
            RobloxGroupsApiRolePermissionsForEntityResponsePermissions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _permissions = d.pop("permissions", UNSET)
        permissions: RobloxGroupsApiRolePermissionsForEntityResponsePermissions | Unset
        if isinstance(_permissions, Unset):
            permissions = UNSET
        else:
            permissions = RobloxGroupsApiRolePermissionsForEntityResponsePermissions.from_dict(_permissions)

        roblox_groups_api_role_permissions_for_entity_response = cls(
            permissions=permissions,
        )

        return roblox_groups_api_role_permissions_for_entity_response
