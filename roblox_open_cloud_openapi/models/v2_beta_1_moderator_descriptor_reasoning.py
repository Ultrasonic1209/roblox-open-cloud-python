from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V2Beta1ModeratorDescriptorReasoning")


@_attrs_define
class V2Beta1ModeratorDescriptorReasoning:
    """A collection of moderator descriptor reasonings.

    Attributes:
        descriptor_name (str | Unset):
        reasoning (str | Unset):
    """

    descriptor_name: str | Unset = UNSET
    reasoning: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        descriptor_name = self.descriptor_name

        reasoning = self.reasoning

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if descriptor_name is not UNSET:
            field_dict["descriptorName"] = descriptor_name
        if reasoning is not UNSET:
            field_dict["reasoning"] = reasoning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        descriptor_name = d.pop("descriptorName", UNSET)

        reasoning = d.pop("reasoning", UNSET)

        v2_beta_1_moderator_descriptor_reasoning = cls(
            descriptor_name=descriptor_name,
            reasoning=reasoning,
        )

        return v2_beta_1_moderator_descriptor_reasoning
