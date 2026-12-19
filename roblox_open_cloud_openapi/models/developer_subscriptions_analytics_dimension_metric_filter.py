from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.developer_subscriptions_analytics_dimension import DeveloperSubscriptionsAnalyticsDimension

T = TypeVar("T", bound="DeveloperSubscriptionsAnalyticsDimensionMetricFilter")


@_attrs_define
class DeveloperSubscriptionsAnalyticsDimensionMetricFilter:
    """Specifies the dimension and its values used to filter analytics query results

    Attributes:
        dimension (DeveloperSubscriptionsAnalyticsDimension): Enum of dimensions that are supported by dev subs creator
            analytics
        values (list[str] | None): The values of the DeveloperSubscriptionsApi.Analytics.RAQI.MetricFilter`1.Dimension
            to use to filter the data.
    """

    dimension: DeveloperSubscriptionsAnalyticsDimension
    values: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension.value

        values: list[str] | None
        if isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dimension": dimension,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dimension = DeveloperSubscriptionsAnalyticsDimension(d.pop("dimension"))

        def _parse_values(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        values = _parse_values(d.pop("values"))

        developer_subscriptions_analytics_dimension_metric_filter = cls(
            dimension=dimension,
            values=values,
        )

        return developer_subscriptions_analytics_dimension_metric_filter
