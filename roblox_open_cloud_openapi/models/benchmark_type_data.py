from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.universe_analytics_insights_api_benchmark_type import UniverseAnalyticsInsightsApiBenchmarkType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.benchmark_type_data_percentile_map import BenchmarkTypeDataPercentileMap


T = TypeVar("T", bound="BenchmarkTypeData")


@_attrs_define
class BenchmarkTypeData:
    """Data for a specific benchmark type containing the universe's percentile ranking and percentile thresholds.

    Attributes:
        benchmark_type (UniverseAnalyticsInsightsApiBenchmarkType | Unset): Benchmark type enumeration for identifying
            different types of benchmarks.
        current_percentile (int | Unset): The universe's percentile ranking within this benchmark type (0-100).
        percentile_map (BenchmarkTypeDataPercentileMap | Unset): Percentile threshold values for this benchmark type
            (e.g., P50, P90).
        genre (str | Unset): Human-readable genre name for genre-based benchmarks (only populated for
            BENCHMARK_TYPE_GENRE).
        benchmark_time (str | Unset): The latest date/time when this benchmark type's data was collected.
            Different benchmark types may have different timestamps due to batch processing timing.
    """

    benchmark_type: UniverseAnalyticsInsightsApiBenchmarkType | Unset = UNSET
    current_percentile: int | Unset = UNSET
    percentile_map: BenchmarkTypeDataPercentileMap | Unset = UNSET
    genre: str | Unset = UNSET
    benchmark_time: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        benchmark_type: str | Unset = UNSET
        if not isinstance(self.benchmark_type, Unset):
            benchmark_type = self.benchmark_type.value

        current_percentile = self.current_percentile

        percentile_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.percentile_map, Unset):
            percentile_map = self.percentile_map.to_dict()

        genre = self.genre

        benchmark_time = self.benchmark_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if benchmark_type is not UNSET:
            field_dict["benchmarkType"] = benchmark_type
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if percentile_map is not UNSET:
            field_dict["percentileMap"] = percentile_map
        if genre is not UNSET:
            field_dict["genre"] = genre
        if benchmark_time is not UNSET:
            field_dict["benchmarkTime"] = benchmark_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.benchmark_type_data_percentile_map import BenchmarkTypeDataPercentileMap  # noqa: PLC0415

        d = dict(src_dict)
        _benchmark_type = d.pop("benchmarkType", UNSET)
        benchmark_type: UniverseAnalyticsInsightsApiBenchmarkType | Unset
        if isinstance(_benchmark_type, Unset):
            benchmark_type = UNSET
        else:
            benchmark_type = UniverseAnalyticsInsightsApiBenchmarkType(_benchmark_type)

        current_percentile = d.pop("currentPercentile", UNSET)

        _percentile_map = d.pop("percentileMap", UNSET)
        percentile_map: BenchmarkTypeDataPercentileMap | Unset
        if isinstance(_percentile_map, Unset):
            percentile_map = UNSET
        else:
            percentile_map = BenchmarkTypeDataPercentileMap.from_dict(_percentile_map)

        genre = d.pop("genre", UNSET)

        benchmark_time = d.pop("benchmarkTime", UNSET)

        benchmark_type_data = cls(
            benchmark_type=benchmark_type,
            current_percentile=current_percentile,
            percentile_map=percentile_map,
            genre=genre,
            benchmark_time=benchmark_time,
        )

        return benchmark_type_data
