from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue


T = TypeVar("T", bound="AbuseReportEvidence")


@_attrs_define
class AbuseReportEvidence:
    """Evidence for abuse report insights.

    Attributes:
        breakdowns (list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset):
    """

    breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        breakdowns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.breakdowns, Unset):
            breakdowns = []
            for breakdowns_item_data in self.breakdowns:
                breakdowns_item = breakdowns_item_data.to_dict()
                breakdowns.append(breakdowns_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if breakdowns is not UNSET:
            field_dict["breakdowns"] = breakdowns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_analytics_insights_api_breakdown_value import UniverseAnalyticsInsightsApiBreakdownValue  # noqa: PLC0415

        d = dict(src_dict)
        _breakdowns = d.pop("breakdowns", UNSET)
        breakdowns: list[UniverseAnalyticsInsightsApiBreakdownValue] | Unset = UNSET
        if _breakdowns is not UNSET:
            breakdowns = []
            for breakdowns_item_data in _breakdowns:
                breakdowns_item = UniverseAnalyticsInsightsApiBreakdownValue.from_dict(breakdowns_item_data)

                breakdowns.append(breakdowns_item)

        abuse_report_evidence = cls(
            breakdowns=breakdowns,
        )

        return abuse_report_evidence
