from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAssetPackageMetadataRequest")


@_attrs_define
class GetAssetPackageMetadataRequest:
    """The request model for the GetAssetPackageMetadata endpoint.

    Attributes:
        asset_id (int | Unset): The id of the asset of the package.
        asset_version_number (int | Unset): The id of the version of the asset of the package.
    """

    asset_id: int | Unset = UNSET
    asset_version_number: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        asset_version_number = self.asset_version_number

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if asset_version_number is not UNSET:
            field_dict["assetVersionNumber"] = asset_version_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("assetId", UNSET)

        asset_version_number = d.pop("assetVersionNumber", UNSET)

        get_asset_package_metadata_request = cls(
            asset_id=asset_id,
            asset_version_number=asset_version_number,
        )

        return get_asset_package_metadata_request
