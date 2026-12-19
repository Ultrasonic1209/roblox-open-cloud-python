from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_creator_controls_geo_restriction import V1Beta1CreatorControlsGeoRestriction


T = TypeVar("T", bound="V1Beta1SaveCreatorControlsGeoRestrictionRequest")


@_attrs_define
class V1Beta1SaveCreatorControlsGeoRestrictionRequest:
    """The request to save the geo restriction for creator controls.

    Attributes:
        universe_id (int | Unset):
        geo_restriction (V1Beta1CreatorControlsGeoRestriction | Unset): Geo restriction for creator controls.
    """

    universe_id: int | Unset = UNSET
    geo_restriction: V1Beta1CreatorControlsGeoRestriction | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        geo_restriction: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo_restriction, Unset):
            geo_restriction = self.geo_restriction.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if geo_restriction is not UNSET:
            field_dict["geoRestriction"] = geo_restriction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_creator_controls_geo_restriction import V1Beta1CreatorControlsGeoRestriction  # noqa: PLC0415

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        _geo_restriction = d.pop("geoRestriction", UNSET)
        geo_restriction: V1Beta1CreatorControlsGeoRestriction | Unset
        if isinstance(_geo_restriction, Unset):
            geo_restriction = UNSET
        else:
            geo_restriction = V1Beta1CreatorControlsGeoRestriction.from_dict(_geo_restriction)

        v1_beta_1_save_creator_controls_geo_restriction_request = cls(
            universe_id=universe_id,
            geo_restriction=geo_restriction,
        )

        return v1_beta_1_save_creator_controls_geo_restriction_request
