from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V2Beta1DescriptorLabel")


@_attrs_define
class V2Beta1DescriptorLabel:
    """
    Attributes:
        name (str | Unset):
        iarc_id (int | Unset):
    """

    name: str | Unset = UNSET
    iarc_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        iarc_id = self.iarc_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if iarc_id is not UNSET:
            field_dict["iarcId"] = iarc_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        iarc_id = d.pop("iarcId", UNSET)

        v2_beta_1_descriptor_label = cls(
            name=name,
            iarc_id=iarc_id,
        )

        return v2_beta_1_descriptor_label
