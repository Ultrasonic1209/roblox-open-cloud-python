from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiOptionResultResponseModel")


@_attrs_define
class RobloxGroupsApiOptionResultResponseModel:
    """The vote count of one answer.

    Attributes:
        option_id (str | Unset): The ID of the answer.
        label (str | Unset): The text of the answer.
        vote_count (int | Unset): The number of votes for the answer.
        percentage (int | Unset): The share of votes for the answer, from 0 to 100.
    """

    option_id: str | Unset = UNSET
    label: str | Unset = UNSET
    vote_count: int | Unset = UNSET
    percentage: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        option_id = self.option_id

        label = self.label

        vote_count = self.vote_count

        percentage = self.percentage

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if option_id is not UNSET:
            field_dict["optionId"] = option_id
        if label is not UNSET:
            field_dict["label"] = label
        if vote_count is not UNSET:
            field_dict["voteCount"] = vote_count
        if percentage is not UNSET:
            field_dict["percentage"] = percentage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        option_id = d.pop("optionId", UNSET)

        label = d.pop("label", UNSET)

        vote_count = d.pop("voteCount", UNSET)

        percentage = d.pop("percentage", UNSET)

        roblox_groups_api_option_result_response_model = cls(
            option_id=option_id,
            label=label,
            vote_count=vote_count,
            percentage=percentage,
        )

        return roblox_groups_api_option_result_response_model
