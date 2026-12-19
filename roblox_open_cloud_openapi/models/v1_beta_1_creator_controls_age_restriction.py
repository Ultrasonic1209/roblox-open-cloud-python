from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V1Beta1CreatorControlsAgeRestriction")


@_attrs_define
class V1Beta1CreatorControlsAgeRestriction:
    """Age restriction for creator controls.

    Attributes:
        minimum_age (int | Unset):
    """

    minimum_age: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        minimum_age = self.minimum_age

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if minimum_age is not UNSET:
            field_dict["minimumAge"] = minimum_age

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        minimum_age = d.pop("minimumAge", UNSET)

        v1_beta_1_creator_controls_age_restriction = cls(
            minimum_age=minimum_age,
        )

        return v1_beta_1_creator_controls_age_restriction
