from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_experience_descriptor_usage import V2Beta1ExperienceDescriptorUsage


T = TypeVar("T", bound="V2Beta1ExperienceDescriptorUsages")


@_attrs_define
class V2Beta1ExperienceDescriptorUsages:
    """A collection of ExperienceDescriptorUsages.

    Attributes:
        items (list[V2Beta1ExperienceDescriptorUsage] | Unset):
    """

    items: list[V2Beta1ExperienceDescriptorUsage] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_experience_descriptor_usage import V2Beta1ExperienceDescriptorUsage  # noqa: PLC0415

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[V2Beta1ExperienceDescriptorUsage] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = V2Beta1ExperienceDescriptorUsage.from_dict(items_item_data)

                items.append(items_item)

        v2_beta_1_experience_descriptor_usages = cls(
            items=items,
        )

        return v2_beta_1_experience_descriptor_usages
