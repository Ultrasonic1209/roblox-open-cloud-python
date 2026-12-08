from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.universe_analytics_insights_api_metric_granularity import UniverseAnalyticsInsightsApiMetricGranularity
from ..models.universe_analytics_insights_api_resource_type import UniverseAnalyticsInsightsApiResourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_breakdown import QueryBreakdown
    from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter


T = TypeVar("T", bound="RaqiQuery")


@_attrs_define
class RaqiQuery:
    """
    Attributes:
        resource_type (UniverseAnalyticsInsightsApiResourceType | Unset):
        resource_id (str | Unset):
        metric (str | Unset):
        granularity (UniverseAnalyticsInsightsApiMetricGranularity | Unset):
        breakdown (list[QueryBreakdown] | Unset):
        filter_ (list[UniverseAnalyticsInsightsApiQueryFilter] | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        limit (int | Unset):
        pseudo_dimension_values (list[str] | Unset):
        request_summary (bool | Unset):
    """

    resource_type: UniverseAnalyticsInsightsApiResourceType | Unset = UNSET
    resource_id: str | Unset = UNSET
    metric: str | Unset = UNSET
    granularity: UniverseAnalyticsInsightsApiMetricGranularity | Unset = UNSET
    breakdown: list[QueryBreakdown] | Unset = UNSET
    filter_: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET
    start_time: str | Unset = UNSET
    end_time: str | Unset = UNSET
    limit: int | Unset = UNSET
    pseudo_dimension_values: list[str] | Unset = UNSET
    request_summary: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        resource_type: str | Unset = UNSET
        if not isinstance(self.resource_type, Unset):
            resource_type = self.resource_type.value

        resource_id = self.resource_id

        metric = self.metric

        granularity: str | Unset = UNSET
        if not isinstance(self.granularity, Unset):
            granularity = self.granularity.value

        breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = []
            for breakdown_item_data in self.breakdown:
                breakdown_item = breakdown_item_data.to_dict()
                breakdown.append(breakdown_item)

        filter_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = []
            for filter_item_data in self.filter_:
                filter_item = filter_item_data.to_dict()
                filter_.append(filter_item)

        start_time = self.start_time

        end_time = self.end_time

        limit = self.limit

        pseudo_dimension_values: list[str] | Unset = UNSET
        if not isinstance(self.pseudo_dimension_values, Unset):
            pseudo_dimension_values = self.pseudo_dimension_values

        request_summary = self.request_summary

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if resource_id is not UNSET:
            field_dict["resourceId"] = resource_id
        if metric is not UNSET:
            field_dict["metric"] = metric
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if limit is not UNSET:
            field_dict["limit"] = limit
        if pseudo_dimension_values is not UNSET:
            field_dict["pseudoDimensionValues"] = pseudo_dimension_values
        if request_summary is not UNSET:
            field_dict["requestSummary"] = request_summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_breakdown import QueryBreakdown  # noqa: PLC0415
        from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter  # noqa: PLC0415

        d = dict(src_dict)
        _resource_type = d.pop("resourceType", UNSET)
        resource_type: UniverseAnalyticsInsightsApiResourceType | Unset
        if isinstance(_resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = UniverseAnalyticsInsightsApiResourceType(_resource_type)

        resource_id = d.pop("resourceId", UNSET)

        metric = d.pop("metric", UNSET)

        _granularity = d.pop("granularity", UNSET)
        granularity: UniverseAnalyticsInsightsApiMetricGranularity | Unset
        if isinstance(_granularity, Unset):
            granularity = UNSET
        else:
            granularity = UniverseAnalyticsInsightsApiMetricGranularity(_granularity)

        _breakdown = d.pop("breakdown", UNSET)
        breakdown: list[QueryBreakdown] | Unset = UNSET
        if _breakdown is not UNSET:
            breakdown = []
            for breakdown_item_data in _breakdown:
                breakdown_item = QueryBreakdown.from_dict(breakdown_item_data)

                breakdown.append(breakdown_item)

        _filter_ = d.pop("filter", UNSET)
        filter_: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET
        if _filter_ is not UNSET:
            filter_ = []
            for filter_item_data in _filter_:
                filter_item = UniverseAnalyticsInsightsApiQueryFilter.from_dict(filter_item_data)

                filter_.append(filter_item)

        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        limit = d.pop("limit", UNSET)

        pseudo_dimension_values = cast(list[str], d.pop("pseudoDimensionValues", UNSET))

        request_summary = d.pop("requestSummary", UNSET)

        raqi_query = cls(
            resource_type=resource_type,
            resource_id=resource_id,
            metric=metric,
            granularity=granularity,
            breakdown=breakdown,
            filter_=filter_,
            start_time=start_time,
            end_time=end_time,
            limit=limit,
            pseudo_dimension_values=pseudo_dimension_values,
            request_summary=request_summary,
        )

        return raqi_query
