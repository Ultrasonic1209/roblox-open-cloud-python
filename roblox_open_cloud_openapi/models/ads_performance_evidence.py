from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chart import Chart


T = TypeVar("T", bound="AdsPerformanceEvidence")


@_attrs_define
class AdsPerformanceEvidence:
    """Evidence for ads performance insights.

    Attributes:
        period_days (int | Unset): Analysis period in days (typically 7 for L7 analysis)
        ads_plays_l7 (int | Unset): Total plays from sponsored ads
        chart (Chart | Unset): This represents a chart that will be displayed in the frontend.
    """

    period_days: int | Unset = UNSET
    ads_plays_l7: int | Unset = UNSET
    chart: Chart | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        period_days = self.period_days

        ads_plays_l7 = self.ads_plays_l7

        chart: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart, Unset):
            chart = self.chart.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if period_days is not UNSET:
            field_dict["periodDays"] = period_days
        if ads_plays_l7 is not UNSET:
            field_dict["adsPlaysL7"] = ads_plays_l7
        if chart is not UNSET:
            field_dict["chart"] = chart

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart import Chart  # noqa: PLC0415

        d = dict(src_dict)
        period_days = d.pop("periodDays", UNSET)

        ads_plays_l7 = d.pop("adsPlaysL7", UNSET)

        _chart = d.pop("chart", UNSET)
        chart: Chart | Unset
        if isinstance(_chart, Unset):
            chart = UNSET
        else:
            chart = Chart.from_dict(_chart)

        ads_performance_evidence = cls(
            period_days=period_days,
            ads_plays_l7=ads_plays_l7,
            chart=chart,
        )

        return ads_performance_evidence
