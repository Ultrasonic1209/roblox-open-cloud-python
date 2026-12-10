from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_api_avatar_models_v4_outfit_definition import RobloxApiAvatarModelsV4OutfitDefinition


T = TypeVar("T", bound="RobloxApiAvatarModelsV4ResponsePinnedOutfitResponseV4")


@_attrs_define
class RobloxApiAvatarModelsV4ResponsePinnedOutfitResponseV4:
    """Pinned outfit for a universe, or null when nothing is pinned.

    Attributes:
        pinned_outfit (RobloxApiAvatarModelsV4OutfitDefinition | Unset): Details about an outfit.
    """

    pinned_outfit: RobloxApiAvatarModelsV4OutfitDefinition | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pinned_outfit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pinned_outfit, Unset):
            pinned_outfit = self.pinned_outfit.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if pinned_outfit is not UNSET:
            field_dict["pinned_outfit"] = pinned_outfit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_api_avatar_models_v4_outfit_definition import RobloxApiAvatarModelsV4OutfitDefinition  # noqa: PLC0415

        d = dict(src_dict)
        _pinned_outfit = d.pop("pinned_outfit", UNSET)
        pinned_outfit: RobloxApiAvatarModelsV4OutfitDefinition | Unset
        if isinstance(_pinned_outfit, Unset):
            pinned_outfit = UNSET
        else:
            pinned_outfit = RobloxApiAvatarModelsV4OutfitDefinition.from_dict(_pinned_outfit)

        roblox_api_avatar_models_v4_response_pinned_outfit_response_v4 = cls(
            pinned_outfit=pinned_outfit,
        )

        return roblox_api_avatar_models_v4_response_pinned_outfit_response_v4
