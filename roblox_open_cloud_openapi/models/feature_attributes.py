from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feature_attribute import FeatureAttribute


T = TypeVar("T", bound="FeatureAttributes")


@_attrs_define
class FeatureAttributes:
    """A list of feature attributes.

    Attributes:
        values (list[FeatureAttribute] | Unset):
    """

    values: list[FeatureAttribute] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = []
            for values_item_data in self.values:
                values_item = values_item_data.to_dict()
                values.append(values_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feature_attribute import FeatureAttribute  # noqa: PLC0415

        d = dict(src_dict)
        _values = d.pop("values", UNSET)
        values: list[FeatureAttribute] | Unset = UNSET
        if _values is not UNSET:
            values = []
            for values_item_data in _values:
                values_item = FeatureAttribute.from_dict(values_item_data)

                values.append(values_item)

        feature_attributes = cls(
            values=values,
        )

        return feature_attributes
