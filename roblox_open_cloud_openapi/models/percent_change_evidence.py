from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chart import Chart


T = TypeVar("T", bound="PercentChangeEvidence")


@_attrs_define
class PercentChangeEvidence:
    """Evidence for percent change insights.

    Attributes:
        period_days (int | Unset):
        current_value (float | Unset):
        previous_value (float | Unset):
        percent_change (float | Unset):
        chart (Chart | Unset): This represents a chart that will be displayed in the frontend.
        rank (int | Unset):
        benchmark_comparison_rank (int | Unset):
        benchmark_percent_change (float | Unset):
    """

    period_days: int | Unset = UNSET
    current_value: float | Unset = UNSET
    previous_value: float | Unset = UNSET
    percent_change: float | Unset = UNSET
    chart: Chart | Unset = UNSET
    rank: int | Unset = UNSET
    benchmark_comparison_rank: int | Unset = UNSET
    benchmark_percent_change: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period_days = self.period_days

        current_value = self.current_value

        previous_value = self.previous_value

        percent_change = self.percent_change

        chart: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart, Unset):
            chart = self.chart.to_dict()

        rank = self.rank

        benchmark_comparison_rank = self.benchmark_comparison_rank

        benchmark_percent_change = self.benchmark_percent_change

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if period_days is not UNSET:
            field_dict["periodDays"] = period_days
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if previous_value is not UNSET:
            field_dict["previousValue"] = previous_value
        if percent_change is not UNSET:
            field_dict["percentChange"] = percent_change
        if chart is not UNSET:
            field_dict["chart"] = chart
        if rank is not UNSET:
            field_dict["rank"] = rank
        if benchmark_comparison_rank is not UNSET:
            field_dict["benchmarkComparisonRank"] = benchmark_comparison_rank
        if benchmark_percent_change is not UNSET:
            field_dict["benchmarkPercentChange"] = benchmark_percent_change

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart import Chart  # noqa: PLC0415

        d = dict(src_dict)
        period_days = d.pop("periodDays", UNSET)

        current_value = d.pop("currentValue", UNSET)

        previous_value = d.pop("previousValue", UNSET)

        percent_change = d.pop("percentChange", UNSET)

        _chart = d.pop("chart", UNSET)
        chart: Chart | Unset
        if isinstance(_chart, Unset):
            chart = UNSET
        else:
            chart = Chart.from_dict(_chart)

        rank = d.pop("rank", UNSET)

        benchmark_comparison_rank = d.pop("benchmarkComparisonRank", UNSET)

        benchmark_percent_change = d.pop("benchmarkPercentChange", UNSET)

        percent_change_evidence = cls(
            period_days=period_days,
            current_value=current_value,
            previous_value=previous_value,
            percent_change=percent_change,
            chart=chart,
            rank=rank,
            benchmark_comparison_rank=benchmark_comparison_rank,
            benchmark_percent_change=benchmark_percent_change,
        )

        return percent_change_evidence
