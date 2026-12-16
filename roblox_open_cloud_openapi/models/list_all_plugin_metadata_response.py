from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plugin_metadata_dto import PluginMetadataDto


T = TypeVar("T", bound="ListAllPluginMetadataResponse")


@_attrs_define
class ListAllPluginMetadataResponse:
    """
    Attributes:
        plugin_metadata (list[PluginMetadataDto]): Gets or Sets the pluginMetadata Property
        cursor (None | str | Unset): Gets or Sets the cursor Property
    """

    plugin_metadata: list[PluginMetadataDto]
    cursor: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        plugin_metadata = []
        for plugin_metadata_item_data in self.plugin_metadata:
            plugin_metadata_item = plugin_metadata_item_data.to_dict()
            plugin_metadata.append(plugin_metadata_item)

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pluginMetadata": plugin_metadata,
            }
        )
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plugin_metadata_dto import PluginMetadataDto  # noqa: PLC0415

        d = dict(src_dict)
        plugin_metadata = []
        _plugin_metadata = d.pop("pluginMetadata")
        for plugin_metadata_item_data in _plugin_metadata:
            plugin_metadata_item = PluginMetadataDto.from_dict(plugin_metadata_item_data)

            plugin_metadata.append(plugin_metadata_item)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        list_all_plugin_metadata_response = cls(
            plugin_metadata=plugin_metadata,
            cursor=cursor,
        )

        return list_all_plugin_metadata_response
