from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plugin_permission_response_collection import PluginPermissionResponseCollection


T = TypeVar("T", bound="PluginPermissionResponseCollectionPaginatedResponse")


@_attrs_define
class PluginPermissionResponseCollectionPaginatedResponse:
    """
    Attributes:
        data (list[PluginPermissionResponseCollection] | None | Unset):
        next_cursor (None | str | Unset):
    """

    data: list[PluginPermissionResponseCollection] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, list):
            data = []
            for data_type_0_item_data in self.data:
                data_type_0_item = data_type_0_item_data.to_dict()
                data.append(data_type_0_item)

        else:
            data = self.data

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plugin_permission_response_collection import PluginPermissionResponseCollection  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_data(data: object) -> list[PluginPermissionResponseCollection] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                data_type_0 = []
                _data_type_0 = data
                for data_type_0_item_data in _data_type_0:
                    data_type_0_item = PluginPermissionResponseCollection.from_dict(data_type_0_item_data)

                    data_type_0.append(data_type_0_item)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PluginPermissionResponseCollection] | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        plugin_permission_response_collection_paginated_response = cls(
            data=data,
            next_cursor=next_cursor,
        )

        return plugin_permission_response_collection_paginated_response
