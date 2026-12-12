from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetCreatorDevexEligibleRobuxResponse")


@_attrs_define
class GetCreatorDevexEligibleRobuxResponse:
    """GetCreatorDevexEligibleRobuxResponse

    Attributes:
        eligible_robux (int): Eligible Robux
        updated_utc (datetime.datetime): When eligible robux was updated
    """

    eligible_robux: int
    updated_utc: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        eligible_robux = self.eligible_robux

        updated_utc = self.updated_utc.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "eligibleRobux": eligible_robux,
                "updatedUtc": updated_utc,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        eligible_robux = d.pop("eligibleRobux")

        updated_utc = datetime.datetime.fromisoformat(d.pop("updatedUtc"))

        get_creator_devex_eligible_robux_response = cls(
            eligible_robux=eligible_robux,
            updated_utc=updated_utc,
        )

        return get_creator_devex_eligible_robux_response
