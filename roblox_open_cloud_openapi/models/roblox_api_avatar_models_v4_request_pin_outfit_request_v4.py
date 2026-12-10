from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxApiAvatarModelsV4RequestPinOutfitRequestV4")


@_attrs_define
class RobloxApiAvatarModelsV4RequestPinOutfitRequestV4:
    """Request body for pinning or unpinning an outfit.

    Attributes:
        universe_id (str | Unset): Universe the outfit is pinned in.
        outfit_id (str | Unset): Outfit to pin or unpin.
        old_outfit_id (str | Unset): Current pin, when the caller wants a compare-and-swap.
    """

    universe_id: str | Unset = UNSET
    outfit_id: str | Unset = UNSET
    old_outfit_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        outfit_id = self.outfit_id

        old_outfit_id = self.old_outfit_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if outfit_id is not UNSET:
            field_dict["outfitId"] = outfit_id
        if old_outfit_id is not UNSET:
            field_dict["oldOutfitId"] = old_outfit_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        outfit_id = d.pop("outfitId", UNSET)

        old_outfit_id = d.pop("oldOutfitId", UNSET)

        roblox_api_avatar_models_v4_request_pin_outfit_request_v4 = cls(
            universe_id=universe_id,
            outfit_id=outfit_id,
            old_outfit_id=old_outfit_id,
        )

        return roblox_api_avatar_models_v4_request_pin_outfit_request_v4
