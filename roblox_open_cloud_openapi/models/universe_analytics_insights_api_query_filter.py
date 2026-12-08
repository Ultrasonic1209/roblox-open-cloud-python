from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.universe_analytics_insights_api_filter_operation import UniverseAnalyticsInsightsApiFilterOperation
from ..types import UNSET, Unset

T = TypeVar("T", bound="UniverseAnalyticsInsightsApiQueryFilter")


@_attrs_define
class UniverseAnalyticsInsightsApiQueryFilter:
    """
    Attributes:
        dimension (str | Unset):
        values (list[str] | Unset):
        operation (UniverseAnalyticsInsightsApiFilterOperation | Unset):
    """

    dimension: str | Unset = UNSET
    values: list[str] | Unset = UNSET
    operation: UniverseAnalyticsInsightsApiFilterOperation | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        operation: str | Unset = UNSET
        if not isinstance(self.operation, Unset):
            operation = self.operation.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dimension is not UNSET:
            field_dict["dimension"] = dimension
        if values is not UNSET:
            field_dict["values"] = values
        if operation is not UNSET:
            field_dict["operation"] = operation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dimension = d.pop("dimension", UNSET)

        values = cast(list[str], d.pop("values", UNSET))

        _operation = d.pop("operation", UNSET)
        operation: UniverseAnalyticsInsightsApiFilterOperation | Unset
        if isinstance(_operation, Unset):
            operation = UNSET
        else:
            operation = UniverseAnalyticsInsightsApiFilterOperation(_operation)

        universe_analytics_insights_api_query_filter = cls(
            dimension=dimension,
            values=values,
            operation=operation,
        )

        return universe_analytics_insights_api_query_filter
