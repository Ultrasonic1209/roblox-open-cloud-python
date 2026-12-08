from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UniverseAnalyticsInsightsApiBreakdownValue")


@_attrs_define
class UniverseAnalyticsInsightsApiBreakdownValue:
    """
    Attributes:
        dimension (str | Unset):
        value (str | Unset):
        display_value (str | Unset):
        variant_key (str | Unset):
    """

    dimension: str | Unset = UNSET
    value: str | Unset = UNSET
    display_value: str | Unset = UNSET
    variant_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension

        value = self.value

        display_value = self.display_value

        variant_key = self.variant_key

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dimension is not UNSET:
            field_dict["dimension"] = dimension
        if value is not UNSET:
            field_dict["value"] = value
        if display_value is not UNSET:
            field_dict["displayValue"] = display_value
        if variant_key is not UNSET:
            field_dict["variantKey"] = variant_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dimension = d.pop("dimension", UNSET)

        value = d.pop("value", UNSET)

        display_value = d.pop("displayValue", UNSET)

        variant_key = d.pop("variantKey", UNSET)

        universe_analytics_insights_api_breakdown_value = cls(
            dimension=dimension,
            value=value,
            display_value=display_value,
            variant_key=variant_key,
        )

        return universe_analytics_insights_api_breakdown_value
