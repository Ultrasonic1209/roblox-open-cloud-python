from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="BatchGetGamePassConfigsRequest")


@_attrs_define
class BatchGetGamePassConfigsRequest:
    """Request object to get game pass configs by their ids

    Attributes:
        game_pass_ids (list[int]): The ids of the game passes to get configs for
    """

    game_pass_ids: list[int]

    def to_dict(self) -> dict[str, Any]:
        game_pass_ids = self.game_pass_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "gamePassIds": game_pass_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        game_pass_ids = cast(list[int], d.pop("gamePassIds"))

        batch_get_game_pass_configs_request = cls(
            game_pass_ids=game_pass_ids,
        )

        return batch_get_game_pass_configs_request
