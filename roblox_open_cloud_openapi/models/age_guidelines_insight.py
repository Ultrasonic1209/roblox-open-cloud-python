from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgeGuidelinesInsight")


@_attrs_define
class AgeGuidelinesInsight:
    """Insight for age guidelines.

    Attributes:
        has_age_guidelines (bool | Unset):
    """

    has_age_guidelines: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        has_age_guidelines = self.has_age_guidelines

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if has_age_guidelines is not UNSET:
            field_dict["hasAgeGuidelines"] = has_age_guidelines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        has_age_guidelines = d.pop("hasAgeGuidelines", UNSET)

        age_guidelines_insight = cls(
            has_age_guidelines=has_age_guidelines,
        )

        return age_guidelines_insight
