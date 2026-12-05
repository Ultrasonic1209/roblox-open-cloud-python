from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier


T = TypeVar("T", bound="DeepCopiedAsset")


@_attrs_define
class DeepCopiedAsset:
    """Represents the result of a successful deep copy operation.

    Attributes:
        source_asset_identifier (ExternalSourceAssetIdentifier | None): The
            CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the source asset that was deeply copied.
        destination_asset_id (int): The ID of the destination asset that was created.
    """

    source_asset_identifier: ExternalSourceAssetIdentifier | None
    destination_asset_id: int

    def to_dict(self) -> dict[str, Any]:
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        source_asset_identifier: dict[str, Any] | None
        if isinstance(self.source_asset_identifier, ExternalSourceAssetIdentifier):
            source_asset_identifier = self.source_asset_identifier.to_dict()
        else:
            source_asset_identifier = self.source_asset_identifier

        destination_asset_id = self.destination_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sourceAssetIdentifier": source_asset_identifier,
                "destinationAssetId": destination_asset_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_source_asset_identifier(data: object) -> ExternalSourceAssetIdentifier | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_asset_identifier_type_1 = ExternalSourceAssetIdentifier.from_dict(data)

                return source_asset_identifier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalSourceAssetIdentifier | None, data)

        source_asset_identifier = _parse_source_asset_identifier(d.pop("sourceAssetIdentifier"))

        destination_asset_id = d.pop("destinationAssetId")

        deep_copied_asset = cls(
            source_asset_identifier=source_asset_identifier,
            destination_asset_id=destination_asset_id,
        )

        return deep_copied_asset
