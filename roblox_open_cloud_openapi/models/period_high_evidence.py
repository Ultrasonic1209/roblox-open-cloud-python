from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chart import Chart


T = TypeVar("T", bound="PeriodHighEvidence")


@_attrs_define
class PeriodHighEvidence:
    """Evidence for period high insights.

    Attributes:
        period_days (int | Unset):
        chart (Chart | Unset): This represents a chart that will be displayed in the frontend.
        current_value (float | Unset): Shows the current value used to generate the metric.
    """

    period_days: int | Unset = UNSET
    chart: Chart | Unset = UNSET
    current_value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period_days = self.period_days

        chart: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart, Unset):
            chart = self.chart.to_dict()

        current_value = self.current_value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if period_days is not UNSET:
            field_dict["periodDays"] = period_days
        if chart is not UNSET:
            field_dict["chart"] = chart
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart import Chart  # noqa: PLC0415

        d = dict(src_dict)
        period_days = d.pop("periodDays", UNSET)

        _chart = d.pop("chart", UNSET)
        chart: Chart | Unset
        if isinstance(_chart, Unset):
            chart = UNSET
        else:
            chart = Chart.from_dict(_chart)

        current_value = d.pop("currentValue", UNSET)

        period_high_evidence = cls(
            period_days=period_days,
            chart=chart,
            current_value=current_value,
        )

        return period_high_evidence
