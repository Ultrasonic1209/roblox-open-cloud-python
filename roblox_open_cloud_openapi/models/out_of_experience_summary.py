from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.external_eligibility import ExternalEligibility

T = TypeVar("T", bound="OutOfExperienceSummary")


@_attrs_define
class OutOfExperienceSummary:
    """Aggregate out-of-experience eligibility for a shop.

    Attributes:
        external_eligibility (ExternalEligibility): Whether a shop item is eligible to appear on out-of-experience
            surfaces
            (Homepage, Omnisearch, etc.).
    """

    external_eligibility: ExternalEligibility

    def to_dict(self) -> dict[str, Any]:
        external_eligibility = self.external_eligibility.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "externalEligibility": external_eligibility,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external_eligibility = ExternalEligibility(d.pop("externalEligibility"))

        out_of_experience_summary = cls(
            external_eligibility=external_eligibility,
        )

        return out_of_experience_summary
