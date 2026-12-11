from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DisplayProperties")


@_attrs_define
class DisplayProperties:
    """Display properties for thumbnail customization

    Attributes:
        background_type (None | str | Unset):
        background_value (None | str | Unset):
        emote_asset_id (int | None | Unset):
    """

    background_type: None | str | Unset = UNSET
    background_value: None | str | Unset = UNSET
    emote_asset_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        background_type: None | str | Unset
        if isinstance(self.background_type, Unset):
            background_type = UNSET
        else:
            background_type = self.background_type

        background_value: None | str | Unset
        if isinstance(self.background_value, Unset):
            background_value = UNSET
        else:
            background_value = self.background_value

        emote_asset_id: int | None | Unset
        if isinstance(self.emote_asset_id, Unset):
            emote_asset_id = UNSET
        else:
            emote_asset_id = self.emote_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if background_type is not UNSET:
            field_dict["backgroundType"] = background_type
        if background_value is not UNSET:
            field_dict["backgroundValue"] = background_value
        if emote_asset_id is not UNSET:
            field_dict["emoteAssetId"] = emote_asset_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_background_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_type = _parse_background_type(d.pop("backgroundType", UNSET))

        def _parse_background_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_value = _parse_background_value(d.pop("backgroundValue", UNSET))

        def _parse_emote_asset_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        emote_asset_id = _parse_emote_asset_id(d.pop("emoteAssetId", UNSET))

        display_properties = cls(
            background_type=background_type,
            background_value=background_value,
            emote_asset_id=emote_asset_id,
        )

        return display_properties
