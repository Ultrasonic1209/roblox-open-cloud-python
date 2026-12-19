from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_creator_controls_age_restriction import V1Beta1CreatorControlsAgeRestriction


T = TypeVar("T", bound="V1Beta1SaveCreatorControlsAgeRestrictionRequest")


@_attrs_define
class V1Beta1SaveCreatorControlsAgeRestrictionRequest:
    """The request to save the age restriction for creator controls.

    Attributes:
        universe_id (int | Unset):
        age_restriction (V1Beta1CreatorControlsAgeRestriction | Unset): Age restriction for creator controls.
    """

    universe_id: int | Unset = UNSET
    age_restriction: V1Beta1CreatorControlsAgeRestriction | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        age_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_restriction, Unset):
            age_restriction = self.age_restriction.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if age_restriction is not UNSET:
            field_dict["ageRestriction"] = age_restriction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_creator_controls_age_restriction import V1Beta1CreatorControlsAgeRestriction  # noqa: PLC0415

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        _age_restriction = d.pop("ageRestriction", UNSET)
        age_restriction: V1Beta1CreatorControlsAgeRestriction | Unset
        if isinstance(_age_restriction, Unset):
            age_restriction = UNSET
        else:
            age_restriction = V1Beta1CreatorControlsAgeRestriction.from_dict(_age_restriction)

        v1_beta_1_save_creator_controls_age_restriction_request = cls(
            universe_id=universe_id,
            age_restriction=age_restriction,
        )

        return v1_beta_1_save_creator_controls_age_restriction_request
