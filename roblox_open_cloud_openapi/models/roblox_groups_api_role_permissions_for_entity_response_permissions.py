from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.roblox_groups_api_permission_metadata_response import RobloxGroupsApiPermissionMetadataResponse


T = TypeVar("T", bound="RobloxGroupsApiRolePermissionsForEntityResponsePermissions")


@_attrs_define
class RobloxGroupsApiRolePermissionsForEntityResponsePermissions:
    """The permissions of the role on the entity. Each key is the internal name of a permission. Each value is the state of
    that permission for the role.
    The set of keys can grow over time.

    """

    additional_properties: dict[str, RobloxGroupsApiPermissionMetadataResponse] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_permission_metadata_response import RobloxGroupsApiPermissionMetadataResponse  # noqa: PLC0415

        d = dict(src_dict)
        roblox_groups_api_role_permissions_for_entity_response_permissions = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = RobloxGroupsApiPermissionMetadataResponse.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        roblox_groups_api_role_permissions_for_entity_response_permissions.additional_properties = additional_properties
        return roblox_groups_api_role_permissions_for_entity_response_permissions

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> RobloxGroupsApiPermissionMetadataResponse:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: RobloxGroupsApiPermissionMetadataResponse) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
