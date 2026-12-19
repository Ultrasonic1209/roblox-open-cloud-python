from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V1Beta1ExperienceDescriptorDimensionUsage")


@_attrs_define
class V1Beta1ExperienceDescriptorDimensionUsage:
    """A content descriptor dimension usage for an experience.

    Attributes:
        dimension_name (str | Unset):
        dimension_value (str | Unset):
    """

    dimension_name: str | Unset = UNSET
    dimension_value: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dimension_name = self.dimension_name

        dimension_value = self.dimension_value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dimension_name is not UNSET:
            field_dict["dimensionName"] = dimension_name
        if dimension_value is not UNSET:
            field_dict["dimensionValue"] = dimension_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dimension_name = d.pop("dimensionName", UNSET)

        dimension_value = d.pop("dimensionValue", UNSET)

        v1_beta_1_experience_descriptor_dimension_usage = cls(
            dimension_name=dimension_name,
            dimension_value=dimension_value,
        )

        return v1_beta_1_experience_descriptor_dimension_usage
