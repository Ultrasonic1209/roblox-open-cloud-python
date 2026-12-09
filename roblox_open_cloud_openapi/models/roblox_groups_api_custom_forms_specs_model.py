from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_custom_forms_section_model import RobloxGroupsApiCustomFormsSectionModel


T = TypeVar("T", bound="RobloxGroupsApiCustomFormsSpecsModel")


@_attrs_define
class RobloxGroupsApiCustomFormsSpecsModel:
    """The questions of a poll.

    Attributes:
        sections (list[RobloxGroupsApiCustomFormsSectionModel] | Unset): The sections of the poll.
    """

    sections: list[RobloxGroupsApiCustomFormsSectionModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = []
            for sections_item_data in self.sections:
                sections_item = sections_item_data.to_dict()
                sections.append(sections_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sections is not UNSET:
            field_dict["sections"] = sections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_custom_forms_section_model import RobloxGroupsApiCustomFormsSectionModel  # noqa: PLC0415

        d = dict(src_dict)
        _sections = d.pop("sections", UNSET)
        sections: list[RobloxGroupsApiCustomFormsSectionModel] | Unset = UNSET
        if _sections is not UNSET:
            sections = []
            for sections_item_data in _sections:
                sections_item = RobloxGroupsApiCustomFormsSectionModel.from_dict(sections_item_data)

                sections.append(sections_item)

        roblox_groups_api_custom_forms_specs_model = cls(
            sections=sections,
        )

        return roblox_groups_api_custom_forms_specs_model
