from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_api_field_result_response_model_field_type import (
    RobloxGroupsApiFieldResultResponseModelFieldType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_option_result_response_model import RobloxGroupsApiOptionResultResponseModel


T = TypeVar("T", bound="RobloxGroupsApiFieldResultResponseModel")


@_attrs_define
class RobloxGroupsApiFieldResultResponseModel:
    """The vote counts of one question.

    Attributes:
        field_id (str | Unset): The ID of the question.
        label (str | Unset): The text of the question.
        field_type (RobloxGroupsApiFieldResultResponseModelFieldType | Unset): The type of the question. ['Invalid' = 0,
            'Radio' = 1, 'Checkbox' = 2]
        option_results (list[RobloxGroupsApiOptionResultResponseModel] | Unset): The vote counts of each answer.
    """

    field_id: str | Unset = UNSET
    label: str | Unset = UNSET
    field_type: RobloxGroupsApiFieldResultResponseModelFieldType | Unset = UNSET
    option_results: list[RobloxGroupsApiOptionResultResponseModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        label = self.label

        field_type: str | Unset = UNSET
        if not isinstance(self.field_type, Unset):
            field_type = self.field_type.value

        option_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.option_results, Unset):
            option_results = []
            for option_results_item_data in self.option_results:
                option_results_item = option_results_item_data.to_dict()
                option_results.append(option_results_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if field_id is not UNSET:
            field_dict["fieldId"] = field_id
        if label is not UNSET:
            field_dict["label"] = label
        if field_type is not UNSET:
            field_dict["fieldType"] = field_type
        if option_results is not UNSET:
            field_dict["optionResults"] = option_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_option_result_response_model import RobloxGroupsApiOptionResultResponseModel  # noqa: PLC0415

        d = dict(src_dict)
        field_id = d.pop("fieldId", UNSET)

        label = d.pop("label", UNSET)

        _field_type = d.pop("fieldType", UNSET)
        field_type: RobloxGroupsApiFieldResultResponseModelFieldType | Unset
        if isinstance(_field_type, Unset):
            field_type = UNSET
        else:
            field_type = RobloxGroupsApiFieldResultResponseModelFieldType(_field_type)

        _option_results = d.pop("optionResults", UNSET)
        option_results: list[RobloxGroupsApiOptionResultResponseModel] | Unset = UNSET
        if _option_results is not UNSET:
            option_results = []
            for option_results_item_data in _option_results:
                option_results_item = RobloxGroupsApiOptionResultResponseModel.from_dict(option_results_item_data)

                option_results.append(option_results_item)

        roblox_groups_api_field_result_response_model = cls(
            field_id=field_id,
            label=label,
            field_type=field_type,
            option_results=option_results,
        )

        return roblox_groups_api_field_result_response_model
