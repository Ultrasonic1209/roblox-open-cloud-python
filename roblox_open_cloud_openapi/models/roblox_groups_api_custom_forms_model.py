from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_api_custom_forms_model_form_type import RobloxGroupsApiCustomFormsModelFormType
from ..models.roblox_groups_api_custom_forms_model_vertical import RobloxGroupsApiCustomFormsModelVertical
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_aggregated_results_response_model import (
        RobloxGroupsApiAggregatedResultsResponseModel,
    )
    from ..models.roblox_groups_api_custom_forms_specs_model import RobloxGroupsApiCustomFormsSpecsModel
    from ..models.roblox_groups_api_user_response_response_model import RobloxGroupsApiUserResponseResponseModel


T = TypeVar("T", bound="RobloxGroupsApiCustomFormsModel")


@_attrs_define
class RobloxGroupsApiCustomFormsModel:
    """A poll: its questions, its results, and the caller's answer.

    Attributes:
        form_id (int | Unset): The ID of the poll.
        vertical (RobloxGroupsApiCustomFormsModelVertical | Unset): The product that owns the poll. ['Invalid' = 0,
            'Announcements' = 1]
        group_id (str | Unset): The ID of the group.
        title (str | Unset): The title of the poll.
        description (str | Unset): The description of the poll.
        created_by (int | Unset): The user ID of the poll's creator.
        created_time (datetime.datetime | Unset): When the poll was created (UTC).
        form_type (RobloxGroupsApiCustomFormsModelFormType | Unset): The type of the form. ['Invalid' = 0, 'Poll' = 1]
        form_specs (RobloxGroupsApiCustomFormsSpecsModel | Unset): The questions of a poll.
        results (RobloxGroupsApiAggregatedResultsResponseModel | Unset): The vote counts of a poll.
        user_response (RobloxGroupsApiUserResponseResponseModel | Unset): The caller's answer to a poll.
    """

    form_id: int | Unset = UNSET
    vertical: RobloxGroupsApiCustomFormsModelVertical | Unset = UNSET
    group_id: str | Unset = UNSET
    title: str | Unset = UNSET
    description: str | Unset = UNSET
    created_by: int | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    form_type: RobloxGroupsApiCustomFormsModelFormType | Unset = UNSET
    form_specs: RobloxGroupsApiCustomFormsSpecsModel | Unset = UNSET
    results: RobloxGroupsApiAggregatedResultsResponseModel | Unset = UNSET
    user_response: RobloxGroupsApiUserResponseResponseModel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        form_id = self.form_id

        vertical: str | Unset = UNSET
        if not isinstance(self.vertical, Unset):
            vertical = self.vertical.value

        group_id = self.group_id

        title = self.title

        description = self.description

        created_by = self.created_by

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        form_type: str | Unset = UNSET
        if not isinstance(self.form_type, Unset):
            form_type = self.form_type.value

        form_specs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.form_specs, Unset):
            form_specs = self.form_specs.to_dict()

        results: dict[str, Any] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = self.results.to_dict()

        user_response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user_response, Unset):
            user_response = self.user_response.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if form_id is not UNSET:
            field_dict["formId"] = form_id
        if vertical is not UNSET:
            field_dict["vertical"] = vertical
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if form_type is not UNSET:
            field_dict["formType"] = form_type
        if form_specs is not UNSET:
            field_dict["formSpecs"] = form_specs
        if results is not UNSET:
            field_dict["results"] = results
        if user_response is not UNSET:
            field_dict["userResponse"] = user_response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_aggregated_results_response_model import (
            RobloxGroupsApiAggregatedResultsResponseModel,  # noqa: PLC0415
        )
        from ..models.roblox_groups_api_custom_forms_specs_model import RobloxGroupsApiCustomFormsSpecsModel  # noqa: PLC0415
        from ..models.roblox_groups_api_user_response_response_model import RobloxGroupsApiUserResponseResponseModel  # noqa: PLC0415

        d = dict(src_dict)
        form_id = d.pop("formId", UNSET)

        _vertical = d.pop("vertical", UNSET)
        vertical: RobloxGroupsApiCustomFormsModelVertical | Unset
        if isinstance(_vertical, Unset):
            vertical = UNSET
        else:
            vertical = RobloxGroupsApiCustomFormsModelVertical(_vertical)

        group_id = d.pop("groupId", UNSET)

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

        created_by = d.pop("createdBy", UNSET)

        _created_time = d.pop("createdTime", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _form_type = d.pop("formType", UNSET)
        form_type: RobloxGroupsApiCustomFormsModelFormType | Unset
        if isinstance(_form_type, Unset):
            form_type = UNSET
        else:
            form_type = RobloxGroupsApiCustomFormsModelFormType(_form_type)

        _form_specs = d.pop("formSpecs", UNSET)
        form_specs: RobloxGroupsApiCustomFormsSpecsModel | Unset
        if isinstance(_form_specs, Unset):
            form_specs = UNSET
        else:
            form_specs = RobloxGroupsApiCustomFormsSpecsModel.from_dict(_form_specs)

        _results = d.pop("results", UNSET)
        results: RobloxGroupsApiAggregatedResultsResponseModel | Unset
        if isinstance(_results, Unset):
            results = UNSET
        else:
            results = RobloxGroupsApiAggregatedResultsResponseModel.from_dict(_results)

        _user_response = d.pop("userResponse", UNSET)
        user_response: RobloxGroupsApiUserResponseResponseModel | Unset
        if isinstance(_user_response, Unset):
            user_response = UNSET
        else:
            user_response = RobloxGroupsApiUserResponseResponseModel.from_dict(_user_response)

        roblox_groups_api_custom_forms_model = cls(
            form_id=form_id,
            vertical=vertical,
            group_id=group_id,
            title=title,
            description=description,
            created_by=created_by,
            created_time=created_time,
            form_type=form_type,
            form_specs=form_specs,
            results=results,
            user_response=user_response,
        )

        return roblox_groups_api_custom_forms_model
