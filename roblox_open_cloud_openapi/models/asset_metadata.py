from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.creator_asset_tooling_api_asset_type import CreatorAssetToolingApiAssetType

if TYPE_CHECKING:
    from ..models.creator_asset_tooling_api_creator import CreatorAssetToolingApiCreator


T = TypeVar("T", bound="AssetMetadata")


@_attrs_define
class AssetMetadata:
    """Representation of an asset's core metadata.

    Attributes:
        asset_type (CreatorAssetToolingApiAssetType):
        asset_name (None | str): The metadata of the asset.
        asset_description (None | str): The description of the asset.
        creator (CreatorAssetToolingApiCreator | None): The creator of the asset.
    """

    asset_type: CreatorAssetToolingApiAssetType
    asset_name: None | str
    asset_description: None | str
    creator: CreatorAssetToolingApiCreator | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_asset_tooling_api_creator import CreatorAssetToolingApiCreator  # noqa: PLC0415

        asset_type = self.asset_type.value

        asset_name: None | str
        asset_name = self.asset_name

        asset_description: None | str
        asset_description = self.asset_description

        creator: dict[str, Any] | None
        if isinstance(self.creator, CreatorAssetToolingApiCreator):
            creator = self.creator.to_dict()
        else:
            creator = self.creator

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assetType": asset_type,
                "assetName": asset_name,
                "assetDescription": asset_description,
                "creator": creator,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_asset_tooling_api_creator import CreatorAssetToolingApiCreator  # noqa: PLC0415

        d = dict(src_dict)
        asset_type = CreatorAssetToolingApiAssetType(d.pop("assetType"))

        def _parse_asset_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        asset_name = _parse_asset_name(d.pop("assetName"))

        def _parse_asset_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        asset_description = _parse_asset_description(d.pop("assetDescription"))

        def _parse_creator(data: object) -> CreatorAssetToolingApiCreator | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_type_1 = CreatorAssetToolingApiCreator.from_dict(data)

                return creator_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorAssetToolingApiCreator | None, data)

        creator = _parse_creator(d.pop("creator"))

        asset_metadata = cls(
            asset_type=asset_type,
            asset_name=asset_name,
            asset_description=asset_description,
            creator=creator,
        )

        return asset_metadata
