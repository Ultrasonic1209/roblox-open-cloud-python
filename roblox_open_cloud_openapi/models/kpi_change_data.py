from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.significance_level import SignificanceLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue
    from ..models.universe_analytics_insights_api_query_filter import UniverseAnalyticsInsightsApiQueryFilter


T = TypeVar("T", bound="KpiChangeData")


@_attrs_define
class KpiChangeData:
    """The data definition for KPI change signal.

    Attributes:
        current_value (float | Unset):
        previous_value (float | Unset):
        absolute_change (float | Unset):
        percent_change (float | Unset):
        impact (float | Unset):
        benchmark_comparison_rank (int | Unset):
        benchmark_percent_change (float | Unset):
        impact_overall_dimensions (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
        significance (SignificanceLevel | Unset): The significance level of the signal.
        breakdowns (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
        filters (list[UniverseAnalyticsInsightsApiQueryFilter] | Unset):
    """

    current_value: float | Unset = UNSET
    previous_value: float | Unset = UNSET
    absolute_change: float | Unset = UNSET
    percent_change: float | Unset = UNSET
    impact: float | Unset = UNSET
    benchmark_comparison_rank: int | Unset = UNSET
    benchmark_percent_change: float | Unset = UNSET
    impact_overall_dimensions: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
    significance: SignificanceLevel | Unset = UNSET
    breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
    filters: list[UniverseAnalyticsInsightsApiQueryFilter] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_value = self.current_value

        previous_value = self.previous_value

        absolute_change = self.absolute_change

        percent_change = self.percent_change

        impact = self.impact

        benchmark_comparison_rank = self.benchmark_comparison_rank

        benchmark_percent_change = self.benchmark_percent_change

        impact_overall_dimensions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.impact_overall_dimensions, Unset):
            impact_overall_dimensions = []
            for impact_overall_dimensions_item_data in self.impact_overall_dimensions:
                impact_overall_dimensions_item = impact_overall_dimensions_item_data.to_dict()
                impact_overall_dimensions.append(impact_overall_dimensions_item)

        significance: str | Unset = UNSET
        if not isinstance(self.significance, Unset):
            significance = self.significance.value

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
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if previous_value is not UNSET:
            field_dict["previousValue"] = previous_value
        if absolute_change is not UNSET:
            field_dict["absoluteChange"] = absolute_change
        if percent_change is not UNSET:
            field_dict["percentChange"] = percent_change
        if impact is not UNSET:
            field_dict["impact"] = impact
        if benchmark_comparison_rank is not UNSET:
            field_dict["benchmarkComparisonRank"] = benchmark_comparison_rank
        if benchmark_percent_change is not UNSET:
            field_dict["benchmarkPercentChange"] = benchmark_percent_change
        if impact_overall_dimensions is not UNSET:
            field_dict["impactOverallDimensions"] = impact_overall_dimensions
        if significance is not UNSET:
            field_dict["significance"] = significance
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
        current_value = d.pop("currentValue", UNSET)

        previous_value = d.pop("previousValue", UNSET)

        absolute_change = d.pop("absoluteChange", UNSET)

        percent_change = d.pop("percentChange", UNSET)

        impact = d.pop("impact", UNSET)

        benchmark_comparison_rank = d.pop("benchmarkComparisonRank", UNSET)

        benchmark_percent_change = d.pop("benchmarkPercentChange", UNSET)

        _impact_overall_dimensions = d.pop("impactOverallDimensions", UNSET)
        impact_overall_dimensions: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
        if _impact_overall_dimensions is not UNSET:
            impact_overall_dimensions = []
            for impact_overall_dimensions_item_data in _impact_overall_dimensions:
                impact_overall_dimensions_item = UniverseAnalyticsInsightsApiBreakdownValue.from_dict(
                    impact_overall_dimensions_item_data
                )

                impact_overall_dimensions.append(impact_overall_dimensions_item)

        _significance = d.pop("significance", UNSET)
        significance: SignificanceLevel | Unset
        if isinstance(_significance, Unset):
            significance = UNSET
        else:
            significance = SignificanceLevel(_significance)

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

        kpi_change_data = cls(
            current_value=current_value,
            previous_value=previous_value,
            absolute_change=absolute_change,
            percent_change=percent_change,
            impact=impact,
            benchmark_comparison_rank=benchmark_comparison_rank,
            benchmark_percent_change=benchmark_percent_change,
            impact_overall_dimensions=impact_overall_dimensions,
            significance=significance,
            breakdowns=breakdowns,
            filters=filters,
        )

        return kpi_change_data
