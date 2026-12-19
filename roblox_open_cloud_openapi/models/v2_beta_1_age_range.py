from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V2Beta1AgeRange")


@_attrs_define
class V2Beta1AgeRange:
    """The range of ages this usage applies to (e.g. Usage for paid random item for UK would have this age_range set)

    Attributes:
        min_age_inclusive (int | Unset):
        max_age_inclusive (int | Unset):
    """

    min_age_inclusive: int | Unset = UNSET
    max_age_inclusive: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        min_age_inclusive = self.min_age_inclusive

        max_age_inclusive = self.max_age_inclusive

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if min_age_inclusive is not UNSET:
            field_dict["minAgeInclusive"] = min_age_inclusive
        if max_age_inclusive is not UNSET:
            field_dict["maxAgeInclusive"] = max_age_inclusive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_age_inclusive = d.pop("minAgeInclusive", UNSET)

        max_age_inclusive = d.pop("maxAgeInclusive", UNSET)

        v2_beta_1_age_range = cls(
            min_age_inclusive=min_age_inclusive,
            max_age_inclusive=max_age_inclusive,
        )

        return v2_beta_1_age_range
