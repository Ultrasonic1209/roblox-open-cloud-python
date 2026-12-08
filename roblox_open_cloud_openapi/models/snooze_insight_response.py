from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SnoozeInsightResponse")


@_attrs_define
class SnoozeInsightResponse:
    """The response message for SnoozeInsight.

    Attributes:
        end_utc_time (str | Unset):
    """

    end_utc_time: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        end_utc_time = self.end_utc_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if end_utc_time is not UNSET:
            field_dict["endUtcTime"] = end_utc_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_utc_time = d.pop("endUtcTime", UNSET)

        snooze_insight_response = cls(
            end_utc_time=end_utc_time,
        )

        return snooze_insight_response
