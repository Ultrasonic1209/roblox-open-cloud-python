from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FeatureAttribute")


@_attrs_define
class FeatureAttribute:
    """An attribute of the feature.

    Attributes:
        key (str | Unset):
        value (str | Unset):
        description (str | Unset):
    """

    key: str | Unset = UNSET
    value: str | Unset = UNSET
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if value is not UNSET:
            field_dict["value"] = value
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        value = d.pop("value", UNSET)

        description = d.pop("description", UNSET)

        feature_attribute = cls(
            key=key,
            value=value,
            description=description,
        )

        return feature_attribute
