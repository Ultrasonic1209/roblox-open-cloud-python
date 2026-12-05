from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_resolved_permissions_for_entity_response_permissions import (
        RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions,
    )


T = TypeVar("T", bound="RobloxGroupsApiResolvedPermissionsForEntityResponse")


@_attrs_define
class RobloxGroupsApiResolvedPermissionsForEntityResponse:
    """The permissions that the caller has on an entity.

    Attributes:
        permissions (RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions | Unset): The permissions of the
            caller on the entity. Each key is the internal name of a permission. Each value is true when the caller has the
            permission. Otherwise it is false.
            The set of keys can grow over time.
    """

    permissions: RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions | Unset = UNSET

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
        from ..models.roblox_groups_api_resolved_permissions_for_entity_response_permissions import (
            RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _permissions = d.pop("permissions", UNSET)
        permissions: RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions | Unset
        if isinstance(_permissions, Unset):
            permissions = UNSET
        else:
            permissions = RobloxGroupsApiResolvedPermissionsForEntityResponsePermissions.from_dict(_permissions)

        roblox_groups_api_resolved_permissions_for_entity_response = cls(
            permissions=permissions,
        )

        return roblox_groups_api_resolved_permissions_for_entity_response
