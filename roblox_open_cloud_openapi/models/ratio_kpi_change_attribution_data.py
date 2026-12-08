from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue


T = TypeVar("T", bound="RatioKpiChangeAttributionData")


@_attrs_define
class RatioKpiChangeAttributionData:
    """The data definition for ratio KPI change signals.
    Numerator/denominator metric definition will be inferred from the `metric` field in parent Signal message.
    e.g. D1 retention = L0 returning users / L1 new users.

        Attributes:
            percent_change (float | Unset):
            denominator_percent_change (float | Unset):
            denominator_top_contributors (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
            contributor_denominator_percent_changes (list[float] | Unset):
            contributor_averages (list[float] | Unset):
    """

    percent_change: float | Unset = UNSET
    denominator_percent_change: float | Unset = UNSET
    denominator_top_contributors: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
    contributor_denominator_percent_changes: list[float] | Unset = UNSET
    contributor_averages: list[float] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        percent_change = self.percent_change

        denominator_percent_change = self.denominator_percent_change

        denominator_top_contributors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.denominator_top_contributors, Unset):
            denominator_top_contributors = []
            for denominator_top_contributors_item_data in self.denominator_top_contributors:
                denominator_top_contributors_item = denominator_top_contributors_item_data.to_dict()
                denominator_top_contributors.append(denominator_top_contributors_item)

        contributor_denominator_percent_changes: list[float] | Unset = UNSET
        if not isinstance(self.contributor_denominator_percent_changes, Unset):
            contributor_denominator_percent_changes = self.contributor_denominator_percent_changes

        contributor_averages: list[float] | Unset = UNSET
        if not isinstance(self.contributor_averages, Unset):
            contributor_averages = self.contributor_averages

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if percent_change is not UNSET:
            field_dict["percentChange"] = percent_change
        if denominator_percent_change is not UNSET:
            field_dict["denominatorPercentChange"] = denominator_percent_change
        if denominator_top_contributors is not UNSET:
            field_dict["denominatorTopContributors"] = denominator_top_contributors
        if contributor_denominator_percent_changes is not UNSET:
            field_dict["contributorDenominatorPercentChanges"] = contributor_denominator_percent_changes
        if contributor_averages is not UNSET:
            field_dict["contributorAverages"] = contributor_averages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue  # noqa: PLC0415

        d = dict(src_dict)
        percent_change = d.pop("percentChange", UNSET)

        denominator_percent_change = d.pop("denominatorPercentChange", UNSET)

        _denominator_top_contributors = d.pop("denominatorTopContributors", UNSET)
        denominator_top_contributors: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
        if _denominator_top_contributors is not UNSET:
            denominator_top_contributors = []
            for denominator_top_contributors_item_data in _denominator_top_contributors:
                denominator_top_contributors_item = UniverseAnalyticsInsightsApiBreakdownValue.from_dict(
                    denominator_top_contributors_item_data
                )

                denominator_top_contributors.append(denominator_top_contributors_item)

        contributor_denominator_percent_changes = cast(
            list[float], d.pop("contributorDenominatorPercentChanges", UNSET)
        )

        contributor_averages = cast(list[float], d.pop("contributorAverages", UNSET))

        ratio_kpi_change_attribution_data = cls(
            percent_change=percent_change,
            denominator_percent_change=denominator_percent_change,
            denominator_top_contributors=denominator_top_contributors,
            contributor_denominator_percent_changes=contributor_denominator_percent_changes,
            contributor_averages=contributor_averages,
        )

        return ratio_kpi_change_attribution_data
