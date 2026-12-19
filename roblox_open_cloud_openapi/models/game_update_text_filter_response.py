from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.moderation_level import ModerationLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="GameUpdateTextFilterResponse")


@_attrs_define
class GameUpdateTextFilterResponse:
    """Response to request to filter game update message text.

    Attributes:
        filtered_game_update_text (None | str | Unset): Filtered text.
        is_filtered (bool | Unset): Indicates whether the text was filtered/blocked.
        moderation_level (ModerationLevel | Unset):
    """

    filtered_game_update_text: None | str | Unset = UNSET
    is_filtered: bool | Unset = UNSET
    moderation_level: ModerationLevel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        filtered_game_update_text: None | str | Unset
        if isinstance(self.filtered_game_update_text, Unset):
            filtered_game_update_text = UNSET
        else:
            filtered_game_update_text = self.filtered_game_update_text

        is_filtered = self.is_filtered

        moderation_level: int | Unset = UNSET
        if not isinstance(self.moderation_level, Unset):
            moderation_level = self.moderation_level.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if filtered_game_update_text is not UNSET:
            field_dict["filteredGameUpdateText"] = filtered_game_update_text
        if is_filtered is not UNSET:
            field_dict["isFiltered"] = is_filtered
        if moderation_level is not UNSET:
            field_dict["moderationLevel"] = moderation_level

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_filtered_game_update_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filtered_game_update_text = _parse_filtered_game_update_text(d.pop("filteredGameUpdateText", UNSET))

        is_filtered = d.pop("isFiltered", UNSET)

        _moderation_level = d.pop("moderationLevel", UNSET)
        moderation_level: ModerationLevel | Unset
        if isinstance(_moderation_level, Unset):
            moderation_level = UNSET
        else:
            moderation_level = ModerationLevel(_moderation_level)

        game_update_text_filter_response = cls(
            filtered_game_update_text=filtered_game_update_text,
            is_filtered=is_filtered,
            moderation_level=moderation_level,
        )

        return game_update_text_filter_response
