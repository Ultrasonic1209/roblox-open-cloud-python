from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreatorContactAddress")


@_attrs_define
class CreatorContactAddress:
    """
    Attributes:
        address1 (str):
        address2 (str):
        postal_code (str):
        city (str):
        state (str):
        country (str):
    """

    address1: str
    address2: str
    postal_code: str
    city: str
    state: str
    country: str

    def to_dict(self) -> dict[str, Any]:
        address1 = self.address1

        address2 = self.address2

        postal_code = self.postal_code

        city = self.city

        state = self.state

        country = self.country

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "address1": address1,
                "address2": address2,
                "postalCode": postal_code,
                "city": city,
                "state": state,
                "country": country,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address1 = d.pop("address1")

        address2 = d.pop("address2")

        postal_code = d.pop("postalCode")

        city = d.pop("city")

        state = d.pop("state")

        country = d.pop("country")

        creator_contact_address = cls(
            address1=address1,
            address2=address2,
            postal_code=postal_code,
            city=city,
            state=state,
            country=country,
        )

        return creator_contact_address
