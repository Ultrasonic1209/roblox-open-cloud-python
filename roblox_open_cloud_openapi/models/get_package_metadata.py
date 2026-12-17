from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPackageMetadata")


@_attrs_define
class GetPackageMetadata:
    """
    Attributes:
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        message (None | str | Unset):
    """

    asset_id: int | Unset = UNSET
    asset_version_number: int | Unset = UNSET
    message: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        asset_version_number = self.asset_version_number

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if asset_version_number is not UNSET:
            field_dict["assetVersionNumber"] = asset_version_number
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("assetId", UNSET)

        asset_version_number = d.pop("assetVersionNumber", UNSET)

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        get_package_metadata = cls(
            asset_id=asset_id,
            asset_version_number=asset_version_number,
            message=message,
        )

        return get_package_metadata
