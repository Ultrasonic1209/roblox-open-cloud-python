from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V1Beta1CountryInfo")


@_attrs_define
class V1Beta1CountryInfo:
    """Information about a country including its localized name and code.

    Attributes:
        country_code (str | Unset): ISO 3166-1 alpha-2 country code (e.g., "US", "GB")
        country_name (str | Unset): Full country name (e.g., "United States", "United Kingdom")
    """

    country_code: str | Unset = UNSET
    country_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        country_code = self.country_code

        country_name = self.country_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if country_name is not UNSET:
            field_dict["countryName"] = country_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        country_code = d.pop("countryCode", UNSET)

        country_name = d.pop("countryName", UNSET)

        v1_beta_1_country_info = cls(
            country_code=country_code,
            country_name=country_name,
        )

        return v1_beta_1_country_info
