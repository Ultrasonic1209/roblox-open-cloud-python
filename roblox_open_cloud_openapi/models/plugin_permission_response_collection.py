from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.plugin_permission_response import PluginPermissionResponse


T = TypeVar("T", bound="PluginPermissionResponseCollection")


@_attrs_define
class PluginPermissionResponseCollection:
    """Base class for PluginPermissionResponse Collection

    Attributes:
        plugin_id (int): Gets or sets the Plugin Id.
        permissions (list[PluginPermissionResponse]): Gets or sets the base PluginPermissionResponse collection.
    """

    plugin_id: int
    permissions: list[PluginPermissionResponse]

    def to_dict(self) -> dict[str, Any]:
        plugin_id = self.plugin_id

        permissions = []
        for permissions_item_data in self.permissions:
            permissions_item = permissions_item_data.to_dict()
            permissions.append(permissions_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pluginId": plugin_id,
                "permissions": permissions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plugin_permission_response import PluginPermissionResponse  # noqa: PLC0415

        d = dict(src_dict)
        plugin_id = d.pop("pluginId")

        permissions = []
        _permissions = d.pop("permissions")
        for permissions_item_data in _permissions:
            permissions_item = PluginPermissionResponse.from_dict(permissions_item_data)

            permissions.append(permissions_item)

        plugin_permission_response_collection = cls(
            plugin_id=plugin_id,
            permissions=permissions,
        )

        return plugin_permission_response_collection
