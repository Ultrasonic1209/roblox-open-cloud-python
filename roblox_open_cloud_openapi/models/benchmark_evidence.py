from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chart import Chart


T = TypeVar("T", bound="BenchmarkEvidence")


@_attrs_define
class BenchmarkEvidence:
    """Evidence for benchmark insights.

    Attributes:
        current_value (float | Unset):
        current_percentile (int | Unset):
        chart (Chart | Unset): This represents a chart that will be displayed in the frontend.
    """

    current_value: float | Unset = UNSET
    current_percentile: int | Unset = UNSET
    chart: Chart | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_value = self.current_value

        current_percentile = self.current_percentile

        chart: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart, Unset):
            chart = self.chart.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if chart is not UNSET:
            field_dict["chart"] = chart

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart import Chart  # noqa: PLC0415

        d = dict(src_dict)
        current_value = d.pop("currentValue", UNSET)

        current_percentile = d.pop("currentPercentile", UNSET)

        _chart = d.pop("chart", UNSET)
        chart: Chart | Unset
        if isinstance(_chart, Unset):
            chart = UNSET
        else:
            chart = Chart.from_dict(_chart)

        benchmark_evidence = cls(
            current_value=current_value,
            current_percentile=current_percentile,
            chart=chart,
        )

        return benchmark_evidence
