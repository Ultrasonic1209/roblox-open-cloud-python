from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.player_feedback_example_section import PlayerFeedbackExampleSection


T = TypeVar("T", bound="PlayerFeedbackExamples")


@_attrs_define
class PlayerFeedbackExamples:
    """The data definition for examples for the player feedback summary signal.

    Attributes:
        player_feedback_example_section (list[PlayerFeedbackExampleSection] | Unset):
    """

    player_feedback_example_section: list[PlayerFeedbackExampleSection] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        player_feedback_example_section: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.player_feedback_example_section, Unset):
            player_feedback_example_section = []
            for player_feedback_example_section_item_data in self.player_feedback_example_section:
                player_feedback_example_section_item = player_feedback_example_section_item_data.to_dict()
                player_feedback_example_section.append(player_feedback_example_section_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if player_feedback_example_section is not UNSET:
            field_dict["playerFeedbackExampleSection"] = player_feedback_example_section

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.player_feedback_example_section import PlayerFeedbackExampleSection  # noqa: PLC0415

        d = dict(src_dict)
        _player_feedback_example_section = d.pop("playerFeedbackExampleSection", UNSET)
        player_feedback_example_section: list[PlayerFeedbackExampleSection] | Unset = UNSET
        if _player_feedback_example_section is not UNSET:
            player_feedback_example_section = []
            for player_feedback_example_section_item_data in _player_feedback_example_section:
                player_feedback_example_section_item = PlayerFeedbackExampleSection.from_dict(
                    player_feedback_example_section_item_data
                )

                player_feedback_example_section.append(player_feedback_example_section_item)

        player_feedback_examples = cls(
            player_feedback_example_section=player_feedback_example_section,
        )

        return player_feedback_examples
