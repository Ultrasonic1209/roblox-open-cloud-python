from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreatePluginMetadataRequest")


@_attrs_define
class CreatePluginMetadataRequest:
    """Request model for Create Plugin Metadata endpoint

    Attributes:
        plugin_asset_id (int): Gets or Sets the pluginAssetId Property
        asset_version_id (int): Gets or Sets the assetVersionId Property
        latest_version (int): Gets or Sets the latestVersion Property
        enabled (bool): Gets or Sets the enabled Property
        moderated (bool): Gets or Sets the moderated Property
        plugin_name (str): Gets or Sets the pluginName Property
        auto_update_enabled (bool): Gets or Sets the autoUpdateEnabled Property
    """

    plugin_asset_id: int
    asset_version_id: int
    latest_version: int
    enabled: bool
    moderated: bool
    plugin_name: str
    auto_update_enabled: bool

    def to_dict(self) -> dict[str, Any]:
        plugin_asset_id = self.plugin_asset_id

        asset_version_id = self.asset_version_id

        latest_version = self.latest_version

        enabled = self.enabled

        moderated = self.moderated

        plugin_name = self.plugin_name

        auto_update_enabled = self.auto_update_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pluginAssetId": plugin_asset_id,
                "assetVersionId": asset_version_id,
                "latestVersion": latest_version,
                "enabled": enabled,
                "moderated": moderated,
                "pluginName": plugin_name,
                "autoUpdateEnabled": auto_update_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plugin_asset_id = d.pop("pluginAssetId")

        asset_version_id = d.pop("assetVersionId")

        latest_version = d.pop("latestVersion")

        enabled = d.pop("enabled")

        moderated = d.pop("moderated")

        plugin_name = d.pop("pluginName")

        auto_update_enabled = d.pop("autoUpdateEnabled")

        create_plugin_metadata_request = cls(
            plugin_asset_id=plugin_asset_id,
            asset_version_id=asset_version_id,
            latest_version=latest_version,
            enabled=enabled,
            moderated=moderated,
            plugin_name=plugin_name,
            auto_update_enabled=auto_update_enabled,
        )

        return create_plugin_metadata_request
