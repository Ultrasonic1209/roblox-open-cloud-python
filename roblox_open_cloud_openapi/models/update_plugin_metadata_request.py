from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdatePluginMetadataRequest")


@_attrs_define
class UpdatePluginMetadataRequest:
    """Request model for Update Plugin Metadata endpoint

    Attributes:
        plugin_asset_id (int): Gets or Sets the pluginAssetId Property
        asset_version_id (int | None | Unset): Gets or Sets the assetVersionId Property
        latest_version (int | None | Unset): Gets or Sets the latestVersion Property
        enabled (bool | None | Unset): Gets or Sets the enabled Property
        moderated (bool | None | Unset): Gets or Sets the moderated Property
        plugin_name (None | str | Unset): Gets or Sets the pluginName Property
        auto_update_enabled (bool | None | Unset): Gets or Sets the autoUpdateEnabled Property
    """

    plugin_asset_id: int
    asset_version_id: int | None | Unset = UNSET
    latest_version: int | None | Unset = UNSET
    enabled: bool | None | Unset = UNSET
    moderated: bool | None | Unset = UNSET
    plugin_name: None | str | Unset = UNSET
    auto_update_enabled: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        plugin_asset_id = self.plugin_asset_id

        asset_version_id: int | None | Unset
        if isinstance(self.asset_version_id, Unset):
            asset_version_id = UNSET
        else:
            asset_version_id = self.asset_version_id

        latest_version: int | None | Unset
        if isinstance(self.latest_version, Unset):
            latest_version = UNSET
        else:
            latest_version = self.latest_version

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        moderated: bool | None | Unset
        if isinstance(self.moderated, Unset):
            moderated = UNSET
        else:
            moderated = self.moderated

        plugin_name: None | str | Unset
        if isinstance(self.plugin_name, Unset):
            plugin_name = UNSET
        else:
            plugin_name = self.plugin_name

        auto_update_enabled: bool | None | Unset
        if isinstance(self.auto_update_enabled, Unset):
            auto_update_enabled = UNSET
        else:
            auto_update_enabled = self.auto_update_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pluginAssetId": plugin_asset_id,
            }
        )
        if asset_version_id is not UNSET:
            field_dict["assetVersionId"] = asset_version_id
        if latest_version is not UNSET:
            field_dict["latestVersion"] = latest_version
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if moderated is not UNSET:
            field_dict["moderated"] = moderated
        if plugin_name is not UNSET:
            field_dict["pluginName"] = plugin_name
        if auto_update_enabled is not UNSET:
            field_dict["autoUpdateEnabled"] = auto_update_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plugin_asset_id = d.pop("pluginAssetId")

        def _parse_asset_version_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_version_id = _parse_asset_version_id(d.pop("assetVersionId", UNSET))

        def _parse_latest_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        latest_version = _parse_latest_version(d.pop("latestVersion", UNSET))

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        def _parse_moderated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        moderated = _parse_moderated(d.pop("moderated", UNSET))

        def _parse_plugin_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plugin_name = _parse_plugin_name(d.pop("pluginName", UNSET))

        def _parse_auto_update_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_update_enabled = _parse_auto_update_enabled(d.pop("autoUpdateEnabled", UNSET))

        update_plugin_metadata_request = cls(
            plugin_asset_id=plugin_asset_id,
            asset_version_id=asset_version_id,
            latest_version=latest_version,
            enabled=enabled,
            moderated=moderated,
            plugin_name=plugin_name,
            auto_update_enabled=auto_update_enabled,
        )

        return update_plugin_metadata_request
