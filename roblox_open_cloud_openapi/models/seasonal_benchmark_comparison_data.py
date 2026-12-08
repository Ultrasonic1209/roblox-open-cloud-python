from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.seasonal_benchmark_comparison_type import SeasonalBenchmarkComparisonType
from ..models.seasonal_benchmark_period_type import SeasonalBenchmarkPeriodType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SeasonalBenchmarkComparisonData")


@_attrs_define
class SeasonalBenchmarkComparisonData:
    """The data definition for KPI change benchmark comparisons during seasonal moments (e.g. Holidays).

    Attributes:
        percent_change (float | Unset):
        season_name (str | Unset):
        comparison_type (SeasonalBenchmarkComparisonType | Unset): The enum to represent how a universes' metric
            performs compared to the seasonal trend.
        period_type (SeasonalBenchmarkPeriodType | Unset): The enum to represent which period of the seasonality we are
            in. e.g. the week after New Year's should expect a decline.
    """

    percent_change: float | Unset = UNSET
    season_name: str | Unset = UNSET
    comparison_type: SeasonalBenchmarkComparisonType | Unset = UNSET
    period_type: SeasonalBenchmarkPeriodType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        percent_change = self.percent_change

        season_name = self.season_name

        comparison_type: str | Unset = UNSET
        if not isinstance(self.comparison_type, Unset):
            comparison_type = self.comparison_type.value

        period_type: str | Unset = UNSET
        if not isinstance(self.period_type, Unset):
            period_type = self.period_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if percent_change is not UNSET:
            field_dict["percentChange"] = percent_change
        if season_name is not UNSET:
            field_dict["seasonName"] = season_name
        if comparison_type is not UNSET:
            field_dict["comparisonType"] = comparison_type
        if period_type is not UNSET:
            field_dict["periodType"] = period_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        percent_change = d.pop("percentChange", UNSET)

        season_name = d.pop("seasonName", UNSET)

        _comparison_type = d.pop("comparisonType", UNSET)
        comparison_type: SeasonalBenchmarkComparisonType | Unset
        if isinstance(_comparison_type, Unset):
            comparison_type = UNSET
        else:
            comparison_type = SeasonalBenchmarkComparisonType(_comparison_type)

        _period_type = d.pop("periodType", UNSET)
        period_type: SeasonalBenchmarkPeriodType | Unset
        if isinstance(_period_type, Unset):
            period_type = UNSET
        else:
            period_type = SeasonalBenchmarkPeriodType(_period_type)

        seasonal_benchmark_comparison_data = cls(
            percent_change=percent_change,
            season_name=season_name,
            comparison_type=comparison_type,
            period_type=period_type,
        )

        return seasonal_benchmark_comparison_data
