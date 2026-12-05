from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalSourceAssetIdentifier")


@_attrs_define
class ExternalSourceAssetIdentifier:
    """External representation of a source asset.

    Unlike the CreatorAssetToolingApi.Models.Assets.InternalSourceAssetIdentifier, this representation does not require
    the version number.
    If the version number is not specified, the latest version will be used.

        Attributes:
            source_asset_id (int): The ID of the asset that the operation was initiated for.
            source_asset_version_number (int | None | Unset): The version of the asset that the operation was initiated for.
                If not specified, the latest version will be used.
    """

    source_asset_id: int
    source_asset_version_number: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source_asset_id = self.source_asset_id

        source_asset_version_number: int | None | Unset
        if isinstance(self.source_asset_version_number, Unset):
            source_asset_version_number = UNSET
        else:
            source_asset_version_number = self.source_asset_version_number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sourceAssetId": source_asset_id,
            }
        )
        if source_asset_version_number is not UNSET:
            field_dict["sourceAssetVersionNumber"] = source_asset_version_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_asset_id = d.pop("sourceAssetId")

        def _parse_source_asset_version_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        source_asset_version_number = _parse_source_asset_version_number(d.pop("sourceAssetVersionNumber", UNSET))

        external_source_asset_identifier = cls(
            source_asset_id=source_asset_id,
            source_asset_version_number=source_asset_version_number,
        )

        return external_source_asset_identifier
