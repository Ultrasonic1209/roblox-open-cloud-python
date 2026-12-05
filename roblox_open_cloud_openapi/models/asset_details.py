from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_metadata import AssetMetadata


T = TypeVar("T", bound="AssetDetails")


@_attrs_define
class AssetDetails:
    """Representation of an asset's core details.

    Attributes:
        asset_id (int): The id of the asset.
        metadata (AssetMetadata | None): The metadata of the asset.
        version_number (int | None | Unset): The version number of the asset.
    """

    asset_id: int
    metadata: AssetMetadata | None
    version_number: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_metadata import AssetMetadata  # noqa: PLC0415

        asset_id = self.asset_id

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, AssetMetadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        version_number: int | None | Unset
        if isinstance(self.version_number, Unset):
            version_number = UNSET
        else:
            version_number = self.version_number

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assetId": asset_id,
                "metadata": metadata,
            }
        )
        if version_number is not UNSET:
            field_dict["versionNumber"] = version_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_metadata import AssetMetadata  # noqa: PLC0415

        d = dict(src_dict)
        asset_id = d.pop("assetId")

        def _parse_metadata(data: object) -> AssetMetadata | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_1 = AssetMetadata.from_dict(data)

                return metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetMetadata | None, data)

        metadata = _parse_metadata(d.pop("metadata"))

        def _parse_version_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        version_number = _parse_version_number(d.pop("versionNumber", UNSET))

        asset_details = cls(
            asset_id=asset_id,
            metadata=metadata,
            version_number=version_number,
        )

        return asset_details
