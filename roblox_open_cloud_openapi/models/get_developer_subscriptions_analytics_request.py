from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.developer_subscriptions_analytics_dimension import DeveloperSubscriptionsAnalyticsDimension
from ..models.developer_subscriptions_analytics_metric import DeveloperSubscriptionsAnalyticsMetric
from ..models.developer_subscriptions_api_metric_granularity import DeveloperSubscriptionsApiMetricGranularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_subscriptions_analytics_dimension_metric_filter import (
        DeveloperSubscriptionsAnalyticsDimensionMetricFilter,
    )


T = TypeVar("T", bound="GetDeveloperSubscriptionsAnalyticsRequest")


@_attrs_define
class GetDeveloperSubscriptionsAnalyticsRequest:
    """Request model for GetDeveloperSubscriptionsAnalytics.

    Attributes:
        metric (DeveloperSubscriptionsAnalyticsMetric): Enum for dev subs analytics metrics.
        start_time (datetime.datetime): The inclusive start of the time range to fetch the metric datapoints for.
            If serialized from an API then date should be given in ISO date string format.
        end_time (datetime.datetime): The inclusive end of the time range to fetch the metric datapoints for.
            If serialized from an API then date should be given in ISO date string format.
        granularity (DeveloperSubscriptionsApiMetricGranularity): The time frame for the metrics
        truncate_product_breakdown (bool | Unset): Indicates whether a breakdown by
            DeveloperSubscriptionsApi.Analytics.DeveloperSubscriptionsAnalyticsDimension.DeveloperSubscriptionProduct
            should be truncated. This defaults to true to avoid cluttering the creator dashboard UI charts, the primary
            consumer
            of the API. The truncation size is given in
            DeveloperSubscriptionsApi.Properties.Settings.TopDimensionValuesLimit.
        breakdown (list[DeveloperSubscriptionsAnalyticsDimension] | None | Unset): The metric analytics will be broken
            down along the specified dimensions.
        filter_ (list[DeveloperSubscriptionsAnalyticsDimensionMetricFilter] | None | Unset): Results will be filtered to
            include only datapoints for the specified dimension values.
    """

    metric: DeveloperSubscriptionsAnalyticsMetric
    start_time: datetime.datetime
    end_time: datetime.datetime
    granularity: DeveloperSubscriptionsApiMetricGranularity
    truncate_product_breakdown: bool | Unset = UNSET
    breakdown: list[DeveloperSubscriptionsAnalyticsDimension] | None | Unset = UNSET
    filter_: list[DeveloperSubscriptionsAnalyticsDimensionMetricFilter] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric.value

        start_time = self.start_time.isoformat()

        end_time = self.end_time.isoformat()

        granularity = self.granularity.value

        truncate_product_breakdown = self.truncate_product_breakdown

        breakdown: list[str] | None | Unset
        if isinstance(self.breakdown, Unset):
            breakdown = UNSET
        elif isinstance(self.breakdown, list):
            breakdown = []
            for breakdown_type_0_item_data in self.breakdown:
                breakdown_type_0_item = breakdown_type_0_item_data.value
                breakdown.append(breakdown_type_0_item)

        else:
            breakdown = self.breakdown

        filter_: list[dict[str, Any]] | None | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        elif isinstance(self.filter_, list):
            filter_ = []
            for filter_type_0_item_data in self.filter_:
                filter_type_0_item = filter_type_0_item_data.to_dict()
                filter_.append(filter_type_0_item)

        else:
            filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metric": metric,
                "startTime": start_time,
                "endTime": end_time,
                "granularity": granularity,
            }
        )
        if truncate_product_breakdown is not UNSET:
            field_dict["truncateProductBreakdown"] = truncate_product_breakdown
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_subscriptions_analytics_dimension_metric_filter import (
            DeveloperSubscriptionsAnalyticsDimensionMetricFilter,  # noqa: PLC0415
        )

        d = dict(src_dict)
        metric = DeveloperSubscriptionsAnalyticsMetric(d.pop("metric"))

        start_time = datetime.datetime.fromisoformat(d.pop("startTime"))

        end_time = datetime.datetime.fromisoformat(d.pop("endTime"))

        granularity = DeveloperSubscriptionsApiMetricGranularity(d.pop("granularity"))

        truncate_product_breakdown = d.pop("truncateProductBreakdown", UNSET)

        def _parse_breakdown(data: object) -> list[DeveloperSubscriptionsAnalyticsDimension] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                breakdown_type_0 = []
                _breakdown_type_0 = data
                for breakdown_type_0_item_data in _breakdown_type_0:
                    breakdown_type_0_item = DeveloperSubscriptionsAnalyticsDimension(breakdown_type_0_item_data)

                    breakdown_type_0.append(breakdown_type_0_item)

                return breakdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeveloperSubscriptionsAnalyticsDimension] | None | Unset, data)

        breakdown = _parse_breakdown(d.pop("breakdown", UNSET))

        def _parse_filter_(data: object) -> list[DeveloperSubscriptionsAnalyticsDimensionMetricFilter] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                filter_type_0 = []
                _filter_type_0 = data
                for filter_type_0_item_data in _filter_type_0:
                    filter_type_0_item = DeveloperSubscriptionsAnalyticsDimensionMetricFilter.from_dict(
                        filter_type_0_item_data
                    )

                    filter_type_0.append(filter_type_0_item)

                return filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeveloperSubscriptionsAnalyticsDimensionMetricFilter] | None | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        get_developer_subscriptions_analytics_request = cls(
            metric=metric,
            start_time=start_time,
            end_time=end_time,
            granularity=granularity,
            truncate_product_breakdown=truncate_product_breakdown,
            breakdown=breakdown,
            filter_=filter_,
        )

        return get_developer_subscriptions_analytics_request
