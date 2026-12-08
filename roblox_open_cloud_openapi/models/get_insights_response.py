from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight import Insight


T = TypeVar("T", bound="GetInsightsResponse")


@_attrs_define
class GetInsightsResponse:
    """The response message for GetInsights.

    Attributes:
        insights (list[Insight] | Unset):
        next_cursor (str | Unset):
        previous_cursor (str | Unset):
    """

    insights: list[Insight] | Unset = UNSET
    next_cursor: str | Unset = UNSET
    previous_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        insights: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.insights, Unset):
            insights = []
            for insights_item_data in self.insights:
                insights_item = insights_item_data.to_dict()
                insights.append(insights_item)

        next_cursor = self.next_cursor

        previous_cursor = self.previous_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if insights is not UNSET:
            field_dict["insights"] = insights
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight import Insight  # noqa: PLC0415

        d = dict(src_dict)
        _insights = d.pop("insights", UNSET)
        insights: list[Insight] | Unset = UNSET
        if _insights is not UNSET:
            insights = []
            for insights_item_data in _insights:
                insights_item = Insight.from_dict(insights_item_data)

                insights.append(insights_item)

        next_cursor = d.pop("nextCursor", UNSET)

        previous_cursor = d.pop("previousCursor", UNSET)

        get_insights_response = cls(
            insights=insights,
            next_cursor=next_cursor,
            previous_cursor=previous_cursor,
        )

        return get_insights_response
