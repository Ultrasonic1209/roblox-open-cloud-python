from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiResponseValueResponseModel")


@_attrs_define
class RobloxGroupsApiResponseValueResponseModel:
    """The answer the caller chose for one question.

    Attributes:
        choice_option_id (str | Unset): The ID of the chosen answer, for a single-choice question.
        multi_choice_option_ids (list[str] | Unset): The IDs of the chosen answers, for a multiple-choice question.
    """

    choice_option_id: str | Unset = UNSET
    multi_choice_option_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        choice_option_id = self.choice_option_id

        multi_choice_option_ids: list[str] | Unset = UNSET
        if not isinstance(self.multi_choice_option_ids, Unset):
            multi_choice_option_ids = self.multi_choice_option_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if choice_option_id is not UNSET:
            field_dict["choiceOptionId"] = choice_option_id
        if multi_choice_option_ids is not UNSET:
            field_dict["multiChoiceOptionIds"] = multi_choice_option_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        choice_option_id = d.pop("choiceOptionId", UNSET)

        multi_choice_option_ids = cast(list[str], d.pop("multiChoiceOptionIds", UNSET))

        roblox_groups_api_response_value_response_model = cls(
            choice_option_id=choice_option_id,
            multi_choice_option_ids=multi_choice_option_ids,
        )

        return roblox_groups_api_response_value_response_model
