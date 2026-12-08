from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.universe_analytics_insights_api_benchmark_type import UniverseAnalyticsInsightsApiBenchmarkType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.benchmark_type_data import BenchmarkTypeData
    from ..models.get_benchmark_scorecard_response_percentile_map import GetBenchmarkScorecardResponsePercentileMap


T = TypeVar("T", bound="GetBenchmarkScorecardResponse")


@_attrs_define
class GetBenchmarkScorecardResponse:
    """
    Attributes:
        metric_time (str | Unset): Legacy fields (for backwards compatibility) - DEPRECATED
        current_value (float | Unset):
        current_percentile (int | Unset):
        percent_change (float | Unset):
        percentile_map (GetBenchmarkScorecardResponsePercentileMap | Unset):
        available_benchmarks (list[BenchmarkTypeData] | Unset): New fields for multi-benchmark support
        recommended_type (UniverseAnalyticsInsightsApiBenchmarkType | Unset): Benchmark type enumeration for identifying
            different types of benchmarks.
        benchmark_time (str | Unset): When this benchmark data was collected.
        metric_current_value (float | Unset): Shared data that's the same across all benchmark types
            Current value of the metric (e.g., 1200 DAU).
        metric_percent_change (float | Unset):
    """

    metric_time: str | Unset = UNSET
    current_value: float | Unset = UNSET
    current_percentile: int | Unset = UNSET
    percent_change: float | Unset = UNSET
    percentile_map: GetBenchmarkScorecardResponsePercentileMap | Unset = UNSET
    available_benchmarks: list[BenchmarkTypeData] | Unset = UNSET
    recommended_type: UniverseAnalyticsInsightsApiBenchmarkType | Unset = UNSET
    benchmark_time: str | Unset = UNSET
    metric_current_value: float | Unset = UNSET
    metric_percent_change: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        metric_time = self.metric_time

        current_value = self.current_value

        current_percentile = self.current_percentile

        percent_change = self.percent_change

        percentile_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.percentile_map, Unset):
            percentile_map = self.percentile_map.to_dict()

        available_benchmarks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_benchmarks, Unset):
            available_benchmarks = []
            for available_benchmarks_item_data in self.available_benchmarks:
                available_benchmarks_item = available_benchmarks_item_data.to_dict()
                available_benchmarks.append(available_benchmarks_item)

        recommended_type: str | Unset = UNSET
        if not isinstance(self.recommended_type, Unset):
            recommended_type = self.recommended_type.value

        benchmark_time = self.benchmark_time

        metric_current_value = self.metric_current_value

        metric_percent_change = self.metric_percent_change

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if metric_time is not UNSET:
            field_dict["metricTime"] = metric_time
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if percent_change is not UNSET:
            field_dict["percentChange"] = percent_change
        if percentile_map is not UNSET:
            field_dict["percentileMap"] = percentile_map
        if available_benchmarks is not UNSET:
            field_dict["availableBenchmarks"] = available_benchmarks
        if recommended_type is not UNSET:
            field_dict["recommendedType"] = recommended_type
        if benchmark_time is not UNSET:
            field_dict["benchmarkTime"] = benchmark_time
        if metric_current_value is not UNSET:
            field_dict["metricCurrentValue"] = metric_current_value
        if metric_percent_change is not UNSET:
            field_dict["metricPercentChange"] = metric_percent_change

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.benchmark_type_data import BenchmarkTypeData  # noqa: PLC0415
        from ..models.get_benchmark_scorecard_response_percentile_map import GetBenchmarkScorecardResponsePercentileMap  # noqa: PLC0415

        d = dict(src_dict)
        metric_time = d.pop("metricTime", UNSET)

        current_value = d.pop("currentValue", UNSET)

        current_percentile = d.pop("currentPercentile", UNSET)

        percent_change = d.pop("percentChange", UNSET)

        _percentile_map = d.pop("percentileMap", UNSET)
        percentile_map: GetBenchmarkScorecardResponsePercentileMap | Unset
        if isinstance(_percentile_map, Unset):
            percentile_map = UNSET
        else:
            percentile_map = GetBenchmarkScorecardResponsePercentileMap.from_dict(_percentile_map)

        _available_benchmarks = d.pop("availableBenchmarks", UNSET)
        available_benchmarks: list[BenchmarkTypeData] | Unset = UNSET
        if _available_benchmarks is not UNSET:
            available_benchmarks = []
            for available_benchmarks_item_data in _available_benchmarks:
                available_benchmarks_item = BenchmarkTypeData.from_dict(available_benchmarks_item_data)

                available_benchmarks.append(available_benchmarks_item)

        _recommended_type = d.pop("recommendedType", UNSET)
        recommended_type: UniverseAnalyticsInsightsApiBenchmarkType | Unset
        if isinstance(_recommended_type, Unset):
            recommended_type = UNSET
        else:
            recommended_type = UniverseAnalyticsInsightsApiBenchmarkType(_recommended_type)

        benchmark_time = d.pop("benchmarkTime", UNSET)

        metric_current_value = d.pop("metricCurrentValue", UNSET)

        metric_percent_change = d.pop("metricPercentChange", UNSET)

        get_benchmark_scorecard_response = cls(
            metric_time=metric_time,
            current_value=current_value,
            current_percentile=current_percentile,
            percent_change=percent_change,
            percentile_map=percentile_map,
            available_benchmarks=available_benchmarks,
            recommended_type=recommended_type,
            benchmark_time=benchmark_time,
            metric_current_value=metric_current_value,
            metric_percent_change=metric_percent_change,
        )

        return get_benchmark_scorecard_response
