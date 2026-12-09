from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_field_result_response_model import RobloxGroupsApiFieldResultResponseModel


T = TypeVar("T", bound="RobloxGroupsApiAggregatedResultsResponseModel")


@_attrs_define
class RobloxGroupsApiAggregatedResultsResponseModel:
    """The vote counts of a poll.

    Attributes:
        total_responses (int | Unset): The number of users who voted.
        field_results (list[RobloxGroupsApiFieldResultResponseModel] | Unset): The vote counts of each question.
    """

    total_responses: int | Unset = UNSET
    field_results: list[RobloxGroupsApiFieldResultResponseModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_responses = self.total_responses

        field_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_results, Unset):
            field_results = []
            for field_results_item_data in self.field_results:
                field_results_item = field_results_item_data.to_dict()
                field_results.append(field_results_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_responses is not UNSET:
            field_dict["totalResponses"] = total_responses
        if field_results is not UNSET:
            field_dict["fieldResults"] = field_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_field_result_response_model import RobloxGroupsApiFieldResultResponseModel  # noqa: PLC0415

        d = dict(src_dict)
        total_responses = d.pop("totalResponses", UNSET)

        _field_results = d.pop("fieldResults", UNSET)
        field_results: list[RobloxGroupsApiFieldResultResponseModel] | Unset = UNSET
        if _field_results is not UNSET:
            field_results = []
            for field_results_item_data in _field_results:
                field_results_item = RobloxGroupsApiFieldResultResponseModel.from_dict(field_results_item_data)

                field_results.append(field_results_item)

        roblox_groups_api_aggregated_results_response_model = cls(
            total_responses=total_responses,
            field_results=field_results,
        )

        return roblox_groups_api_aggregated_results_response_model
