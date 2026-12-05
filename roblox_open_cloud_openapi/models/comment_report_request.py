from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CommentReportRequest")


@_attrs_define
class CommentReportRequest:
    """Request model for reports

    Attributes:
        category (str): The report category
        description (str): The report description
    """

    category: str
    description: str

    def to_dict(self) -> dict[str, Any]:
        category = self.category

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "category": category,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = d.pop("category")

        description = d.pop("description")

        comment_report_request = cls(
            category=category,
            description=description,
        )

        return comment_report_request
