from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubcategoryThumbnailType0")


@_attrs_define
class SubcategoryThumbnailType0:
    """Data class representing a subcategory thumbnail
    These property names are lower-case because obelix doesn't support DataContract/DataMember yet

        Attributes:
            asset_id (int | Unset): The asset id to use for the thumbnail image
            background_color (None | str | Unset): The color to use for the background gradient, in hex format, ex: #FFFFFF
    """

    asset_id: int | Unset = UNSET
    background_color: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        background_color: None | str | Unset
        if isinstance(self.background_color, Unset):
            background_color = UNSET
        else:
            background_color = self.background_color

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if background_color is not UNSET:
            field_dict["backgroundColor"] = background_color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("assetId", UNSET)

        def _parse_background_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_color = _parse_background_color(d.pop("backgroundColor", UNSET))

        subcategory_thumbnail_type_0 = cls(
            asset_id=asset_id,
            background_color=background_color,
        )

        return subcategory_thumbnail_type_0
