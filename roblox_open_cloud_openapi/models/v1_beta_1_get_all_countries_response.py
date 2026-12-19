from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_country_info import V1Beta1CountryInfo


T = TypeVar("T", bound="V1Beta1GetAllCountriesResponse")


@_attrs_define
class V1Beta1GetAllCountriesResponse:
    """The response containing all country names.

    Attributes:
        countries (list[V1Beta1CountryInfo] | Unset):
    """

    countries: list[V1Beta1CountryInfo] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        countries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = []
            for countries_item_data in self.countries:
                countries_item = countries_item_data.to_dict()
                countries.append(countries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if countries is not UNSET:
            field_dict["countries"] = countries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_country_info import V1Beta1CountryInfo  # noqa: PLC0415

        d = dict(src_dict)
        _countries = d.pop("countries", UNSET)
        countries: list[V1Beta1CountryInfo] | Unset = UNSET
        if _countries is not UNSET:
            countries = []
            for countries_item_data in _countries:
                countries_item = V1Beta1CountryInfo.from_dict(countries_item_data)

                countries.append(countries_item)

        v1_beta_1_get_all_countries_response = cls(
            countries=countries,
        )

        return v1_beta_1_get_all_countries_response
