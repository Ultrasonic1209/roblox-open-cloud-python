from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_api_custom_forms_field_model_type import RobloxGroupsApiCustomFormsFieldModelType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_custom_forms_option_model import RobloxGroupsApiCustomFormsOptionModel


T = TypeVar("T", bound="RobloxGroupsApiCustomFormsFieldModel")


@_attrs_define
class RobloxGroupsApiCustomFormsFieldModel:
    """A question of a poll.

    Attributes:
        field_id (str | Unset): The ID of the question.
        type_ (RobloxGroupsApiCustomFormsFieldModelType | Unset): The type of the question, for example single choice.
            ['Invalid' = 0, 'Radio' = 1, 'Checkbox' = 2]
        label (str | Unset): The text of the question.
        options (list[RobloxGroupsApiCustomFormsOptionModel] | Unset): The answers that callers can choose.
    """

    field_id: str | Unset = UNSET
    type_: RobloxGroupsApiCustomFormsFieldModelType | Unset = UNSET
    label: str | Unset = UNSET
    options: list[RobloxGroupsApiCustomFormsOptionModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        label = self.label

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if field_id is not UNSET:
            field_dict["fieldId"] = field_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if label is not UNSET:
            field_dict["label"] = label
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_custom_forms_option_model import RobloxGroupsApiCustomFormsOptionModel  # noqa: PLC0415

        d = dict(src_dict)
        field_id = d.pop("fieldId", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: RobloxGroupsApiCustomFormsFieldModelType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RobloxGroupsApiCustomFormsFieldModelType(_type_)

        label = d.pop("label", UNSET)

        _options = d.pop("options", UNSET)
        options: list[RobloxGroupsApiCustomFormsOptionModel] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = RobloxGroupsApiCustomFormsOptionModel.from_dict(options_item_data)

                options.append(options_item)

        roblox_groups_api_custom_forms_field_model = cls(
            field_id=field_id,
            type_=type_,
            label=label,
            options=options,
        )

        return roblox_groups_api_custom_forms_field_model
