from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiCustomFormsOptionModel")


@_attrs_define
class RobloxGroupsApiCustomFormsOptionModel:
    """An answer that callers can choose for a question.

    Attributes:
        option_id (str | Unset): The ID of the answer.
        label (str | Unset): The text of the answer.
    """

    option_id: str | Unset = UNSET
    label: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        option_id = self.option_id

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if option_id is not UNSET:
            field_dict["optionId"] = option_id
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        option_id = d.pop("optionId", UNSET)

        label = d.pop("label", UNSET)

        roblox_groups_api_custom_forms_option_model = cls(
            option_id=option_id,
            label=label,
        )

        return roblox_groups_api_custom_forms_option_model
