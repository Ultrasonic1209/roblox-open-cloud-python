from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InternalControllerHttpControllerCrashDumpListItem")


@_attrs_define
class InternalControllerHttpControllerCrashDumpListItem:
    """
    Attributes:
        dump_id (str | Unset):
        engine_version (str | Unset):
        place_id (int | Unset):
        place_version (int | Unset):
        server_uptime (int | Unset):
        timestamp (str | Unset):
    """

    dump_id: str | Unset = UNSET
    engine_version: str | Unset = UNSET
    place_id: int | Unset = UNSET
    place_version: int | Unset = UNSET
    server_uptime: int | Unset = UNSET
    timestamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dump_id = self.dump_id

        engine_version = self.engine_version

        place_id = self.place_id

        place_version = self.place_version

        server_uptime = self.server_uptime

        timestamp = self.timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dump_id is not UNSET:
            field_dict["dump_id"] = dump_id
        if engine_version is not UNSET:
            field_dict["engine_version"] = engine_version
        if place_id is not UNSET:
            field_dict["place_id"] = place_id
        if place_version is not UNSET:
            field_dict["place_version"] = place_version
        if server_uptime is not UNSET:
            field_dict["server_uptime"] = server_uptime
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dump_id = d.pop("dump_id", UNSET)

        engine_version = d.pop("engine_version", UNSET)

        place_id = d.pop("place_id", UNSET)

        place_version = d.pop("place_version", UNSET)

        server_uptime = d.pop("server_uptime", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        internal_controller_http_controller_crash_dump_list_item = cls(
            dump_id=dump_id,
            engine_version=engine_version,
            place_id=place_id,
            place_version=place_version,
            server_uptime=server_uptime,
            timestamp=timestamp,
        )

        internal_controller_http_controller_crash_dump_list_item.additional_properties = d
        return internal_controller_http_controller_crash_dump_list_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
