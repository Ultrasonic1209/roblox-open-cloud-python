from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_section import ReportSection


T = TypeVar("T", bound="Report")


@_attrs_define
class Report:
    """The report generated associated with this insight.

    Attributes:
        sections (list[ReportSection] | Unset): The sections within this report.
    """

    sections: list[ReportSection] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = []
            for sections_item_data in self.sections:
                sections_item = sections_item_data.to_dict()
                sections.append(sections_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if sections is not UNSET:
            field_dict["sections"] = sections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_section import ReportSection  # noqa: PLC0415

        d = dict(src_dict)
        _sections = d.pop("sections", UNSET)
        sections: list[ReportSection] | Unset = UNSET
        if _sections is not UNSET:
            sections = []
            for sections_item_data in _sections:
                sections_item = ReportSection.from_dict(sections_item_data)

                sections.append(sections_item)

        report = cls(
            sections=sections,
        )

        return report
