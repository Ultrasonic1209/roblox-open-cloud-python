from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report import Report
    from ..models.signal import Signal


T = TypeVar("T", bound="SummaryReportEvidence")


@_attrs_define
class SummaryReportEvidence:
    """Evidence for generated overview report insights.

    Attributes:
        signals (list[Signal] | Unset): V1 signals used to determine charts to render
        start_utc_time (str | Unset): DEPRECATED FIELDS
        end_utc_time (str | Unset):
        generated_report (str | Unset): V1 cached reports
        report (Report | Unset): The report generated associated with this insight.
        total_number_of_examples (int | Unset): Player Feedback specific field.
            Indicates number of examples used in generating summarized reports.
    """

    signals: list[Signal] | Unset = UNSET
    start_utc_time: str | Unset = UNSET
    end_utc_time: str | Unset = UNSET
    generated_report: str | Unset = UNSET
    report: Report | Unset = UNSET
    total_number_of_examples: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        signals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.signals, Unset):
            signals = []
            for signals_item_data in self.signals:
                signals_item = signals_item_data.to_dict()
                signals.append(signals_item)

        start_utc_time = self.start_utc_time

        end_utc_time = self.end_utc_time

        generated_report = self.generated_report

        report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.report, Unset):
            report = self.report.to_dict()

        total_number_of_examples = self.total_number_of_examples

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if signals is not UNSET:
            field_dict["signals"] = signals
        if start_utc_time is not UNSET:
            field_dict["startUtcTime"] = start_utc_time
        if end_utc_time is not UNSET:
            field_dict["endUtcTime"] = end_utc_time
        if generated_report is not UNSET:
            field_dict["generatedReport"] = generated_report
        if report is not UNSET:
            field_dict["report"] = report
        if total_number_of_examples is not UNSET:
            field_dict["totalNumberOfExamples"] = total_number_of_examples

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report import Report  # noqa: PLC0415
        from ..models.signal import Signal  # noqa: PLC0415

        d = dict(src_dict)
        _signals = d.pop("signals", UNSET)
        signals: list[Signal] | Unset = UNSET
        if _signals is not UNSET:
            signals = []
            for signals_item_data in _signals:
                signals_item = Signal.from_dict(signals_item_data)

                signals.append(signals_item)

        start_utc_time = d.pop("startUtcTime", UNSET)

        end_utc_time = d.pop("endUtcTime", UNSET)

        generated_report = d.pop("generatedReport", UNSET)

        _report = d.pop("report", UNSET)
        report: Report | Unset
        if isinstance(_report, Unset):
            report = UNSET
        else:
            report = Report.from_dict(_report)

        total_number_of_examples = d.pop("totalNumberOfExamples", UNSET)

        summary_report_evidence = cls(
            signals=signals,
            start_utc_time=start_utc_time,
            end_utc_time=end_utc_time,
            generated_report=generated_report,
            report=report,
            total_number_of_examples=total_number_of_examples,
        )

        return summary_report_evidence
