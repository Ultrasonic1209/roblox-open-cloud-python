from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PlayerFeedbackExampleData")


@_attrs_define
class PlayerFeedbackExampleData:
    """The data definition for example data in the player feedback summary section.

    Attributes:
        player_feedback_example (str | Unset):
    """

    player_feedback_example: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        player_feedback_example = self.player_feedback_example

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if player_feedback_example is not UNSET:
            field_dict["playerFeedbackExample"] = player_feedback_example

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        player_feedback_example = d.pop("playerFeedbackExample", UNSET)

        player_feedback_example_data = cls(
            player_feedback_example=player_feedback_example,
        )

        return player_feedback_example_data
