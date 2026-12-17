from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetGroupEligibilityResponse")


@_attrs_define
class GetGroupEligibilityResponse:
    """Contains the GetGroupEligibilityResponse details.

    Attributes:
        is_eligible (bool): Whether a group is eligible for the affiliate program.
    """

    is_eligible: bool

    def to_dict(self) -> dict[str, Any]:
        is_eligible = self.is_eligible

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "IsEligible": is_eligible,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_eligible = d.pop("IsEligible")

        get_group_eligibility_response = cls(
            is_eligible=is_eligible,
        )

        return get_group_eligibility_response
