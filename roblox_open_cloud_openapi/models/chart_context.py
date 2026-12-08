from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.universe_analytics_insights_api_metric_granularity import UniverseAnalyticsInsightsApiMetricGranularity
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter


T = TypeVar("T", bound="ChartContext")


@_attrs_define
class ChartContext:
    """Represents the override for the evidence.

    Attributes:
        start_utc_time (str | Unset):
        end_utc_time (str | Unset):
        breakdown (list[str] | Unset):
        filter_ (list[UniverseAnalyticsInsightsApiQueryFilter] | Unset):
        granularity (UniverseAnalyticsInsightsApiMetricGranularity | Unset):
    """

    start_utc_time: str | Unset = UNSET
    end_utc_time: str | Unset = UNSET
    breakdown: list[str] | Unset = UNSET
    filter_: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET
    granularity: UniverseAnalyticsInsightsApiMetricGranularity | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        start_utc_time = self.start_utc_time

        end_utc_time = self.end_utc_time

        breakdown: list[str] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = self.breakdown

        filter_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = []
            for filter_item_data in self.filter_:
                filter_item = filter_item_data.to_dict()
                filter_.append(filter_item)

        granularity: str | Unset = UNSET
        if not isinstance(self.granularity, Unset):
            granularity = self.granularity.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if start_utc_time is not UNSET:
            field_dict["startUtcTime"] = start_utc_time
        if end_utc_time is not UNSET:
            field_dict["endUtcTime"] = end_utc_time
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if granularity is not UNSET:
            field_dict["granularity"] = granularity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter  # noqa: PLC0415

        d = dict(src_dict)
        start_utc_time = d.pop("startUtcTime", UNSET)

        end_utc_time = d.pop("endUtcTime", UNSET)

        breakdown = cast(list[str], d.pop("breakdown", UNSET))

        _filter_ = d.pop("filter", UNSET)
        filter_: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET
        if _filter_ is not UNSET:
            filter_ = []
            for filter_item_data in _filter_:
                filter_item = UniverseAnalyticsInsightsApiQueryFilter.from_dict(filter_item_data)

                filter_.append(filter_item)

        _granularity = d.pop("granularity", UNSET)
        granularity: UniverseAnalyticsInsightsApiMetricGranularity | Unset
        if isinstance(_granularity, Unset):
            granularity = UNSET
        else:
            granularity = UniverseAnalyticsInsightsApiMetricGranularity(_granularity)

        chart_context = cls(
            start_utc_time=start_utc_time,
            end_utc_time=end_utc_time,
            breakdown=breakdown,
            filter_=filter_,
            granularity=granularity,
        )

        return chart_context
