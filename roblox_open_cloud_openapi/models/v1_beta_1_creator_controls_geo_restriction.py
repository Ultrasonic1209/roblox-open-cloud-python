from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V1Beta1CreatorControlsGeoRestriction")


@_attrs_define
class V1Beta1CreatorControlsGeoRestriction:
    """Geo restriction for creator controls.

    Attributes:
        restricted_countries (list[str] | Unset):
    """

    restricted_countries: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        restricted_countries: list[str] | Unset = UNSET
        if not isinstance(self.restricted_countries, Unset):
            restricted_countries = self.restricted_countries

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if restricted_countries is not UNSET:
            field_dict["restrictedCountries"] = restricted_countries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        restricted_countries = cast(list[str], d.pop("restrictedCountries", UNSET))

        v1_beta_1_creator_controls_geo_restriction = cls(
            restricted_countries=restricted_countries,
        )

        return v1_beta_1_creator_controls_geo_restriction
