from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue
    from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter


T = TypeVar("T", bound="OutlierData")


@_attrs_define
class OutlierData:
    """The data definition for outlier signal.

    Attributes:
        segment_metric_name (str | Unset):
        segment_size (float | Unset):
        segment_metric_percent_change (float | Unset):
        overall_size (float | Unset):
        overall_metric_percent_change (float | Unset):
        breakdowns (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
        filters (list[UniverseAnalyticsInsightsApiQueryFilter] | Unset):
    """

    segment_metric_name: str | Unset = UNSET
    segment_size: float | Unset = UNSET
    segment_metric_percent_change: float | Unset = UNSET
    overall_size: float | Unset = UNSET
    overall_metric_percent_change: float | Unset = UNSET
    breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
    filters: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        segment_metric_name = self.segment_metric_name

        segment_size = self.segment_size

        segment_metric_percent_change = self.segment_metric_percent_change

        overall_size = self.overall_size

        overall_metric_percent_change = self.overall_metric_percent_change

        breakdowns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdowns, Unset):
            breakdowns = []
            for breakdowns_item_data in self.breakdowns:
                breakdowns_item = breakdowns_item_data.to_dict()
                breakdowns.append(breakdowns_item)

        filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item = filters_item_data.to_dict()
                filters.append(filters_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if segment_metric_name is not UNSET:
            field_dict["segmentMetricName"] = segment_metric_name
        if segment_size is not UNSET:
            field_dict["segmentSize"] = segment_size
        if segment_metric_percent_change is not UNSET:
            field_dict["segmentMetricPercentChange"] = segment_metric_percent_change
        if overall_size is not UNSET:
            field_dict["overallSize"] = overall_size
        if overall_metric_percent_change is not UNSET:
            field_dict["overallMetricPercentChange"] = overall_metric_percent_change
        if breakdowns is not UNSET:
            field_dict["breakdowns"] = breakdowns
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue  # noqa: PLC0415
        from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter  # noqa: PLC0415

        d = dict(src_dict)
        segment_metric_name = d.pop("segmentMetricName", UNSET)

        segment_size = d.pop("segmentSize", UNSET)

        segment_metric_percent_change = d.pop("segmentMetricPercentChange", UNSET)

        overall_size = d.pop("overallSize", UNSET)

        overall_metric_percent_change = d.pop("overallMetricPercentChange", UNSET)

        _breakdowns = d.pop("breakdowns", UNSET)
        breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
        if _breakdowns is not UNSET:
            breakdowns = []
            for breakdowns_item_data in _breakdowns:
                breakdowns_item = UniverseAnalyticsInsightsApiBreakdownValue.from_dict(breakdowns_item_data)

                breakdowns.append(breakdowns_item)

        _filters = d.pop("filters", UNSET)
        filters: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET
        if _filters is not UNSET:
            filters = []
            for filters_item_data in _filters:
                filters_item = UniverseAnalyticsInsightsApiQueryFilter.from_dict(filters_item_data)

                filters.append(filters_item)

        outlier_data = cls(
            segment_metric_name=segment_metric_name,
            segment_size=segment_size,
            segment_metric_percent_change=segment_metric_percent_change,
            overall_size=overall_size,
            overall_metric_percent_change=overall_metric_percent_change,
            breakdowns=breakdowns,
            filters=filters,
        )

        return outlier_data
