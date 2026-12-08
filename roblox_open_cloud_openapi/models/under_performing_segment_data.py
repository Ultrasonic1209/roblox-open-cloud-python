from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue


T = TypeVar("T", bound="UnderPerformingSegmentData")


@_attrs_define
class UnderPerformingSegmentData:
    """The data definition for underperforming segments signal.

    Attributes:
        current_percentile (str | Unset):
        current_value (float | Unset):
        segment_metric_name (str | Unset):
        segment_size (float | Unset):
        segment_value (float | Unset):
        breakdowns (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
    """

    current_percentile: str | Unset = UNSET
    current_value: float | Unset = UNSET
    segment_metric_name: str | Unset = UNSET
    segment_size: float | Unset = UNSET
    segment_value: float | Unset = UNSET
    breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_percentile = self.current_percentile

        current_value = self.current_value

        segment_metric_name = self.segment_metric_name

        segment_size = self.segment_size

        segment_value = self.segment_value

        breakdowns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdowns, Unset):
            breakdowns = []
            for breakdowns_item_data in self.breakdowns:
                breakdowns_item = breakdowns_item_data.to_dict()
                breakdowns.append(breakdowns_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if segment_metric_name is not UNSET:
            field_dict["segmentMetricName"] = segment_metric_name
        if segment_size is not UNSET:
            field_dict["segmentSize"] = segment_size
        if segment_value is not UNSET:
            field_dict["segmentValue"] = segment_value
        if breakdowns is not UNSET:
            field_dict["breakdowns"] = breakdowns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue  # noqa: PLC0415

        d = dict(src_dict)
        current_percentile = d.pop("currentPercentile", UNSET)

        current_value = d.pop("currentValue", UNSET)

        segment_metric_name = d.pop("segmentMetricName", UNSET)

        segment_size = d.pop("segmentSize", UNSET)

        segment_value = d.pop("segmentValue", UNSET)

        _breakdowns = d.pop("breakdowns", UNSET)
        breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
        if _breakdowns is not UNSET:
            breakdowns = []
            for breakdowns_item_data in _breakdowns:
                breakdowns_item = UniverseAnalyticsInsightsApiBreakdownValue.from_dict(breakdowns_item_data)

                breakdowns.append(breakdowns_item)

        under_performing_segment_data = cls(
            current_percentile=current_percentile,
            current_value=current_value,
            segment_metric_name=segment_metric_name,
            segment_size=segment_size,
            segment_value=segment_value,
            breakdowns=breakdowns,
        )

        return under_performing_segment_data
