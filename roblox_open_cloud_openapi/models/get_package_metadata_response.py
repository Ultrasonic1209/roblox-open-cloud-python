from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_package_metadata import GetPackageMetadata


T = TypeVar("T", bound="GetPackageMetadataResponse")


@_attrs_define
class GetPackageMetadataResponse:
    """Representation of packages-api get package metadata response

    Attributes:
        data (list[GetPackageMetadata] | None | Unset):
    """

    data: list[GetPackageMetadata] | None | Unset = UNSET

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_package_metadata import GetPackageMetadata  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_data(data: object) -> list[GetPackageMetadata] | None | Unset:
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
                    data_type_0_item = GetPackageMetadata.from_dict(data_type_0_item_data)

                    data_type_0.append(data_type_0_item)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetPackageMetadata] | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        get_package_metadata_response = cls(
            data=data,
        )

        return get_package_metadata_response
