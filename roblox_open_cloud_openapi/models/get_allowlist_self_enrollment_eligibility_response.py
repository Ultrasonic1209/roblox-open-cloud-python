from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetAllowlistSelfEnrollmentEligibilityResponse")


@_attrs_define
class GetAllowlistSelfEnrollmentEligibilityResponse:
    """Whether a universe's creator may self-enroll it in the Core Content allowlist.

    Attributes:
        is_eligible (bool): True when this universe may be self-enrolled: the owner user (or group owner) is on the
            Obelix
            user-id list, and the universe is not already allowlisted or expedited.
    """

    is_eligible: bool

    def to_dict(self) -> dict[str, Any]:
        is_eligible = self.is_eligible

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isEligible": is_eligible,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_eligible = d.pop("isEligible")

        get_allowlist_self_enrollment_eligibility_response = cls(
            is_eligible=is_eligible,
        )

        return get_allowlist_self_enrollment_eligibility_response
