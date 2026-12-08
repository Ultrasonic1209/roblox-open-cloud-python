from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recommendation import Recommendation
    from ..models.report_section_metadata import ReportSectionMetadata
    from ..models.signal import Signal


T = TypeVar("T", bound="ReportSection")


@_attrs_define
class ReportSection:
    """The single section of a report.

    Attributes:
        content (str | Unset): The text to display as report content for a single section.
        signals (list[Signal] | Unset): The signals used to determine UI to display in the canvas.
        recommendations (list[Recommendation] | Unset): Recommendations to include under the section content.
        metadata (ReportSectionMetadata | Unset): Metadata associated with a report section.
    """

    content: str | Unset = UNSET
    signals: list[Signal] | Unset = UNSET
    recommendations: list[Recommendation] | Unset = UNSET
    metadata: ReportSectionMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        signals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.signals, Unset):
            signals = []
            for signals_item_data in self.signals:
                signals_item = signals_item_data.to_dict()
                signals.append(signals_item)

        recommendations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recommendations, Unset):
            recommendations = []
            for recommendations_item_data in self.recommendations:
                recommendations_item = recommendations_item_data.to_dict()
                recommendations.append(recommendations_item)

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if content is not UNSET:
            field_dict["content"] = content
        if signals is not UNSET:
            field_dict["signals"] = signals
        if recommendations is not UNSET:
            field_dict["recommendations"] = recommendations
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recommendation import Recommendation  # noqa: PLC0415
        from ..models.report_section_metadata import ReportSectionMetadata  # noqa: PLC0415
        from ..models.signal import Signal  # noqa: PLC0415

        d = dict(src_dict)
        content = d.pop("content", UNSET)

        _signals = d.pop("signals", UNSET)
        signals: list[Signal] | Unset = UNSET
        if _signals is not UNSET:
            signals = []
            for signals_item_data in _signals:
                signals_item = Signal.from_dict(signals_item_data)

                signals.append(signals_item)

        _recommendations = d.pop("recommendations", UNSET)
        recommendations: list[Recommendation] | Unset = UNSET
        if _recommendations is not UNSET:
            recommendations = []
            for recommendations_item_data in _recommendations:
                recommendations_item = Recommendation.from_dict(recommendations_item_data)

                recommendations.append(recommendations_item)

        _metadata = d.pop("metadata", UNSET)
        metadata: ReportSectionMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = ReportSectionMetadata.from_dict(_metadata)

        report_section = cls(
            content=content,
            signals=signals,
            recommendations=recommendations,
            metadata=metadata,
        )

        return report_section
