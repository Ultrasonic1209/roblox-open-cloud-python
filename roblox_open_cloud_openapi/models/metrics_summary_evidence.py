from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metrics_summary_input import MetricsSummaryInput
    from ..models.report import Report


T = TypeVar("T", bound="MetricsSummaryEvidence")


@_attrs_define
class MetricsSummaryEvidence:
    """Evidence for MetricsSummary insights.

    Attributes:
        input_ (MetricsSummaryInput | Unset): Input for the workflow to generate a summary.
        report (Report | Unset): The report generated associated with this insight.
        workflow_id (str | Unset):
        page_key (str | Unset): Denormalized from input for snooze and retrieval; mirrors MetricsSummaryInput.page_key
            when set.
    """

    input_: MetricsSummaryInput | Unset = UNSET
    report: Report | Unset = UNSET
    workflow_id: str | Unset = UNSET
    page_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

        report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.report, Unset):
            report = self.report.to_dict()

        workflow_id = self.workflow_id

        page_key = self.page_key

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if input_ is not UNSET:
            field_dict["input"] = input_
        if report is not UNSET:
            field_dict["report"] = report
        if workflow_id is not UNSET:
            field_dict["workflowId"] = workflow_id
        if page_key is not UNSET:
            field_dict["pageKey"] = page_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics_summary_input import MetricsSummaryInput  # noqa: PLC0415
        from ..models.report import Report  # noqa: PLC0415

        d = dict(src_dict)
        _input_ = d.pop("input", UNSET)
        input_: MetricsSummaryInput | Unset
        if isinstance(_input_, Unset):
            input_ = UNSET
        else:
            input_ = MetricsSummaryInput.from_dict(_input_)

        _report = d.pop("report", UNSET)
        report: Report | Unset
        if isinstance(_report, Unset):
            report = UNSET
        else:
            report = Report.from_dict(_report)

        workflow_id = d.pop("workflowId", UNSET)

        page_key = d.pop("pageKey", UNSET)

        metrics_summary_evidence = cls(
            input_=input_,
            report=report,
            workflow_id=workflow_id,
            page_key=page_key,
        )

        return metrics_summary_evidence
