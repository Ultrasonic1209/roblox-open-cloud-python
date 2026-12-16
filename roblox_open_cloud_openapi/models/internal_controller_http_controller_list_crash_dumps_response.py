from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.internal_controller_http_controller_crash_dump_list_item import (
        InternalControllerHttpControllerCrashDumpListItem,
    )


T = TypeVar("T", bound="InternalControllerHttpControllerListCrashDumpsResponse")


@_attrs_define
class InternalControllerHttpControllerListCrashDumpsResponse:
    """
    Attributes:
        data (list[InternalControllerHttpControllerCrashDumpListItem] | Unset):
        total (int | Unset):
    """

    data: list[InternalControllerHttpControllerCrashDumpListItem] | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.internal_controller_http_controller_crash_dump_list_item import (
            InternalControllerHttpControllerCrashDumpListItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[InternalControllerHttpControllerCrashDumpListItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = InternalControllerHttpControllerCrashDumpListItem.from_dict(data_item_data)

                data.append(data_item)

        total = d.pop("total", UNSET)

        internal_controller_http_controller_list_crash_dumps_response = cls(
            data=data,
            total=total,
        )

        internal_controller_http_controller_list_crash_dumps_response.additional_properties = d
        return internal_controller_http_controller_list_crash_dumps_response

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
