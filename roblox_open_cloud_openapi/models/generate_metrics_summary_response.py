from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight import Insight
    from ..models.report import Report


T = TypeVar("T", bound="GenerateMetricsSummaryResponse")


@_attrs_define
class GenerateMetricsSummaryResponse:
    """The response to generate a metrics summary.

    Attributes:
        id (str | Unset):
        done (bool | Unset):
        report (Report | Unset): The report generated associated with this insight.
        insight (Insight | Unset): The message that represents a single insight.
    """

    id: str | Unset = UNSET
    done: bool | Unset = UNSET
    report: Report | Unset = UNSET
    insight: Insight | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        done = self.done

        report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.report, Unset):
            report = self.report.to_dict()

        insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.insight, Unset):
            insight = self.insight.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if done is not UNSET:
            field_dict["done"] = done
        if report is not UNSET:
            field_dict["report"] = report
        if insight is not UNSET:
            field_dict["insight"] = insight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight import Insight  # noqa: PLC0415
        from ..models.report import Report  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        done = d.pop("done", UNSET)

        _report = d.pop("report", UNSET)
        report: Report | Unset
        if isinstance(_report, Unset):
            report = UNSET
        else:
            report = Report.from_dict(_report)

        _insight = d.pop("insight", UNSET)
        insight: Insight | Unset
        if isinstance(_insight, Unset):
            insight = UNSET
        else:
            insight = Insight.from_dict(_insight)

        generate_metrics_summary_response = cls(
            id=id,
            done=done,
            report=report,
            insight=insight,
        )

        return generate_metrics_summary_response
