from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.player_feedback_example_data import PlayerFeedbackExampleData


T = TypeVar("T", bound="PlayerFeedbackExampleSection")


@_attrs_define
class PlayerFeedbackExampleSection:
    """The data definition for example sections in the player feedback summary section.

    Attributes:
        tag (str | Unset):
        player_feedback_example_data (list[PlayerFeedbackExampleData] | Unset):
    """

    tag: str | Unset = UNSET
    player_feedback_example_data: list[PlayerFeedbackExampleData] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        tag = self.tag

        player_feedback_example_data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.player_feedback_example_data, Unset):
            player_feedback_example_data = []
            for player_feedback_example_data_item_data in self.player_feedback_example_data:
                player_feedback_example_data_item = player_feedback_example_data_item_data.to_dict()
                player_feedback_example_data.append(player_feedback_example_data_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if tag is not UNSET:
            field_dict["tag"] = tag
        if player_feedback_example_data is not UNSET:
            field_dict["playerFeedbackExampleData"] = player_feedback_example_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.player_feedback_example_data import PlayerFeedbackExampleData  # noqa: PLC0415

        d = dict(src_dict)
        tag = d.pop("tag", UNSET)

        _player_feedback_example_data = d.pop("playerFeedbackExampleData", UNSET)
        player_feedback_example_data: list[PlayerFeedbackExampleData] | Unset = UNSET
        if _player_feedback_example_data is not UNSET:
            player_feedback_example_data = []
            for player_feedback_example_data_item_data in _player_feedback_example_data:
                player_feedback_example_data_item = PlayerFeedbackExampleData.from_dict(
                    player_feedback_example_data_item_data
                )

                player_feedback_example_data.append(player_feedback_example_data_item)

        player_feedback_example_section = cls(
            tag=tag,
            player_feedback_example_data=player_feedback_example_data,
        )

        return player_feedback_example_section
