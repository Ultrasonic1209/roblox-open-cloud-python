from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.game_pass_config_v2 import GamePassConfigV2


T = TypeVar("T", bound="BatchGetGamePassConfigsResponse")


@_attrs_define
class BatchGetGamePassConfigsResponse:
    """Response for getting game passes.

    Attributes:
        game_passes (list[GamePassConfigV2]): The game pass configs.
    """

    game_passes: list[GamePassConfigV2]

    def to_dict(self) -> dict[str, Any]:
        game_passes = []
        for game_passes_item_data in self.game_passes:
            game_passes_item = game_passes_item_data.to_dict()
            game_passes.append(game_passes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "gamePasses": game_passes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.game_pass_config_v2 import GamePassConfigV2  # noqa: PLC0415

        d = dict(src_dict)
        game_passes = []
        _game_passes = d.pop("gamePasses")
        for game_passes_item_data in _game_passes:
            game_passes_item = GamePassConfigV2.from_dict(game_passes_item_data)

            game_passes.append(game_passes_item)

        batch_get_game_pass_configs_response = cls(
            game_passes=game_passes,
        )

        return batch_get_game_pass_configs_response
