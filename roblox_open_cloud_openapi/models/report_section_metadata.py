from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportSectionMetadata")


@_attrs_define
class ReportSectionMetadata:
    """Metadata associated with a report section.

    Attributes:
        new_signal_count (int | Unset):
    """

    new_signal_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        new_signal_count = self.new_signal_count

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if new_signal_count is not UNSET:
            field_dict["newSignalCount"] = new_signal_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        new_signal_count = d.pop("newSignalCount", UNSET)

        report_section_metadata = cls(
            new_signal_count=new_signal_count,
        )

        return report_section_metadata
