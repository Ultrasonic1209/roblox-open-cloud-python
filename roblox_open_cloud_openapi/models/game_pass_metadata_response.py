from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GamePassMetadataResponse")


@_attrs_define
class GamePassMetadataResponse:
    """A class representing metadata for the game pass http service

    Attributes:
        game_pass_max_name_length (int):
        game_pass_max_description_length (int):
        game_pass_min_price (int):
        game_pass_max_price (int):
        game_pass_pixel_image_size (int):
        game_pass_default_icon_asset_id (int):
    """

    game_pass_max_name_length: int
    game_pass_max_description_length: int
    game_pass_min_price: int
    game_pass_max_price: int
    game_pass_pixel_image_size: int
    game_pass_default_icon_asset_id: int

    def to_dict(self) -> dict[str, Any]:
        game_pass_max_name_length = self.game_pass_max_name_length

        game_pass_max_description_length = self.game_pass_max_description_length

        game_pass_min_price = self.game_pass_min_price

        game_pass_max_price = self.game_pass_max_price

        game_pass_pixel_image_size = self.game_pass_pixel_image_size

        game_pass_default_icon_asset_id = self.game_pass_default_icon_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "gamePassMaxNameLength": game_pass_max_name_length,
                "gamePassMaxDescriptionLength": game_pass_max_description_length,
                "gamePassMinPrice": game_pass_min_price,
                "gamePassMaxPrice": game_pass_max_price,
                "GamePassPixelImageSize": game_pass_pixel_image_size,
                "gamePassDefaultIconAssetId": game_pass_default_icon_asset_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        game_pass_max_name_length = d.pop("gamePassMaxNameLength")

        game_pass_max_description_length = d.pop("gamePassMaxDescriptionLength")

        game_pass_min_price = d.pop("gamePassMinPrice")

        game_pass_max_price = d.pop("gamePassMaxPrice")

        game_pass_pixel_image_size = d.pop("GamePassPixelImageSize")

        game_pass_default_icon_asset_id = d.pop("gamePassDefaultIconAssetId")

        game_pass_metadata_response = cls(
            game_pass_max_name_length=game_pass_max_name_length,
            game_pass_max_description_length=game_pass_max_description_length,
            game_pass_min_price=game_pass_min_price,
            game_pass_max_price=game_pass_max_price,
            game_pass_pixel_image_size=game_pass_pixel_image_size,
            game_pass_default_icon_asset_id=game_pass_default_icon_asset_id,
        )

        return game_pass_metadata_response
