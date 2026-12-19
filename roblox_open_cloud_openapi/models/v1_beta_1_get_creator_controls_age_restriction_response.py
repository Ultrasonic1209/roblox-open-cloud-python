from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_creator_controls_age_restriction import V1Beta1CreatorControlsAgeRestriction


T = TypeVar("T", bound="V1Beta1GetCreatorControlsAgeRestrictionResponse")


@_attrs_define
class V1Beta1GetCreatorControlsAgeRestrictionResponse:
    """The response containing the age restriction for creator controls.

    Attributes:
        age_restriction (V1Beta1CreatorControlsAgeRestriction | Unset): Age restriction for creator controls.
    """

    age_restriction: V1Beta1CreatorControlsAgeRestriction | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        age_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_restriction, Unset):
            age_restriction = self.age_restriction.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if age_restriction is not UNSET:
            field_dict["ageRestriction"] = age_restriction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_creator_controls_age_restriction import V1Beta1CreatorControlsAgeRestriction  # noqa: PLC0415

        d = dict(src_dict)
        _age_restriction = d.pop("ageRestriction", UNSET)
        age_restriction: V1Beta1CreatorControlsAgeRestriction | Unset
        if isinstance(_age_restriction, Unset):
            age_restriction = UNSET
        else:
            age_restriction = V1Beta1CreatorControlsAgeRestriction.from_dict(_age_restriction)

        v1_beta_1_get_creator_controls_age_restriction_response = cls(
            age_restriction=age_restriction,
        )

        return v1_beta_1_get_creator_controls_age_restriction_response
