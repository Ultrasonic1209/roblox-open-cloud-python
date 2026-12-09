from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_custom_forms_field_model import RobloxGroupsApiCustomFormsFieldModel


T = TypeVar("T", bound="RobloxGroupsApiCustomFormsSectionModel")


@_attrs_define
class RobloxGroupsApiCustomFormsSectionModel:
    """A section of a poll, with its questions.

    Attributes:
        id (str | Unset): The ID of the section.
        header (str | Unset): The header of the section.
        field_specs (list[RobloxGroupsApiCustomFormsFieldModel] | Unset): The questions in the section.
    """

    id: str | Unset = UNSET
    header: str | Unset = UNSET
    field_specs: list[RobloxGroupsApiCustomFormsFieldModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        header = self.header

        field_specs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.field_specs, Unset):
            field_specs = []
            for field_specs_item_data in self.field_specs:
                field_specs_item = field_specs_item_data.to_dict()
                field_specs.append(field_specs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if header is not UNSET:
            field_dict["header"] = header
        if field_specs is not UNSET:
            field_dict["fieldSpecs"] = field_specs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_custom_forms_field_model import RobloxGroupsApiCustomFormsFieldModel  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        header = d.pop("header", UNSET)

        _field_specs = d.pop("fieldSpecs", UNSET)
        field_specs: list[RobloxGroupsApiCustomFormsFieldModel] | Unset = UNSET
        if _field_specs is not UNSET:
            field_specs = []
            for field_specs_item_data in _field_specs:
                field_specs_item = RobloxGroupsApiCustomFormsFieldModel.from_dict(field_specs_item_data)

                field_specs.append(field_specs_item)

        roblox_groups_api_custom_forms_section_model = cls(
            id=id,
            header=header,
            field_specs=field_specs,
        )

        return roblox_groups_api_custom_forms_section_model
