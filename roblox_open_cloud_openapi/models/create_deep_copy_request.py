from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier


T = TypeVar("T", bound="CreateDeepCopyRequest")


@_attrs_define
class CreateDeepCopyRequest:
    """Request model for creating a deep copy.

    Attributes:
        source_asset_identifier (ExternalSourceAssetIdentifier | None): The
            CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the operation was initiated
            for.
        destination_asset_name (None | str | Unset): The name that the destination asset will be given.
            If not specified, the source asset name will be used.
    """

    source_asset_identifier: ExternalSourceAssetIdentifier | None
    destination_asset_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        source_asset_identifier: dict[str, Any] | None
        if isinstance(self.source_asset_identifier, ExternalSourceAssetIdentifier):
            source_asset_identifier = self.source_asset_identifier.to_dict()
        else:
            source_asset_identifier = self.source_asset_identifier

        destination_asset_name: None | str | Unset
        if isinstance(self.destination_asset_name, Unset):
            destination_asset_name = UNSET
        else:
            destination_asset_name = self.destination_asset_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sourceAssetIdentifier": source_asset_identifier,
            }
        )
        if destination_asset_name is not UNSET:
            field_dict["destinationAssetName"] = destination_asset_name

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

        def _parse_destination_asset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_asset_name = _parse_destination_asset_name(d.pop("destinationAssetName", UNSET))

        create_deep_copy_request = cls(
            source_asset_identifier=source_asset_identifier,
            destination_asset_name=destination_asset_name,
        )

        return create_deep_copy_request
