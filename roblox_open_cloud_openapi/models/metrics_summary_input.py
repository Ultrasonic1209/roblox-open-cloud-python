from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.raqi_query import RaqiQuery


T = TypeVar("T", bound="MetricsSummaryInput")


@_attrs_define
class MetricsSummaryInput:
    """Input for the workflow to generate a summary.

    Attributes:
        start_utc_time (str | Unset):
        end_utc_time (str | Unset):
        queries (list[RaqiQuery] | Unset):
        page_key (str | Unset): Dashboard/page identifier (e.g. FE debugPageName). Used for workflow dedup, snooze keys,
            and per-page prompts.
    """

    start_utc_time: str | Unset = UNSET
    end_utc_time: str | Unset = UNSET
    queries: list[RaqiQuery] | Unset = UNSET
    page_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        start_utc_time = self.start_utc_time

        end_utc_time = self.end_utc_time

        queries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.queries, Unset):
            queries = []
            for queries_item_data in self.queries:
                queries_item = queries_item_data.to_dict()
                queries.append(queries_item)

        page_key = self.page_key

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if start_utc_time is not UNSET:
            field_dict["startUtcTime"] = start_utc_time
        if end_utc_time is not UNSET:
            field_dict["endUtcTime"] = end_utc_time
        if queries is not UNSET:
            field_dict["queries"] = queries
        if page_key is not UNSET:
            field_dict["pageKey"] = page_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.raqi_query import RaqiQuery  # noqa: PLC0415

        d = dict(src_dict)
        start_utc_time = d.pop("startUtcTime", UNSET)

        end_utc_time = d.pop("endUtcTime", UNSET)

        _queries = d.pop("queries", UNSET)
        queries: list[RaqiQuery] | Unset = UNSET
        if _queries is not UNSET:
            queries = []
            for queries_item_data in _queries:
                queries_item = RaqiQuery.from_dict(queries_item_data)

                queries.append(queries_item)

        page_key = d.pop("pageKey", UNSET)

        metrics_summary_input = cls(
            start_utc_time=start_utc_time,
            end_utc_time=end_utc_time,
            queries=queries,
            page_key=page_key,
        )

        return metrics_summary_input
