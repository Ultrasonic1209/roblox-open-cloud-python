from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_user_response_response_model_values import (
        RobloxGroupsApiUserResponseResponseModelValues,
    )


T = TypeVar("T", bound="RobloxGroupsApiUserResponseResponseModel")


@_attrs_define
class RobloxGroupsApiUserResponseResponseModel:
    """The caller's answer to a poll.

    Attributes:
        form_id (int | Unset): The ID of the poll.
        user_id (int | Unset): The user ID of the caller.
        created_time (datetime.datetime | Unset): When the caller voted (UTC).
        values (RobloxGroupsApiUserResponseResponseModelValues | Unset): The caller's answers, by question ID.
    """

    form_id: int | Unset = UNSET
    user_id: int | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    values: RobloxGroupsApiUserResponseResponseModelValues | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        form_id = self.form_id

        user_id = self.user_id

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if form_id is not UNSET:
            field_dict["formId"] = form_id
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_user_response_response_model_values import (
            RobloxGroupsApiUserResponseResponseModelValues,  # noqa: PLC0415
        )

        d = dict(src_dict)
        form_id = d.pop("formId", UNSET)

        user_id = d.pop("userId", UNSET)

        _created_time = d.pop("createdTime", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _values = d.pop("values", UNSET)
        values: RobloxGroupsApiUserResponseResponseModelValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = RobloxGroupsApiUserResponseResponseModelValues.from_dict(_values)

        roblox_groups_api_user_response_response_model = cls(
            form_id=form_id,
            user_id=user_id,
            created_time=created_time,
            values=values,
        )

        return roblox_groups_api_user_response_response_model
