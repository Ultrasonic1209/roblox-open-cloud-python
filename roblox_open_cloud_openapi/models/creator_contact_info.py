from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_contact_type import CreatorContactType

if TYPE_CHECKING:
    from ..models.creator_contact_address import CreatorContactAddress


T = TypeVar("T", bound="CreatorContactInfo")


@_attrs_define
class CreatorContactInfo:
    """
    Attributes:
        contact_type (CreatorContactType):
        name (str):
        email (str):
        address (CreatorContactAddress):
    """

    contact_type: CreatorContactType
    name: str
    email: str
    address: CreatorContactAddress

    def to_dict(self) -> dict[str, Any]:
        contact_type = self.contact_type.value

        name = self.name

        email = self.email

        address = self.address.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "contactType": contact_type,
                "name": name,
                "email": email,
                "address": address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_contact_address import CreatorContactAddress  # noqa: PLC0415

        d = dict(src_dict)
        contact_type = CreatorContactType(d.pop("contactType"))

        name = d.pop("name")

        email = d.pop("email")

        address = CreatorContactAddress.from_dict(d.pop("address"))

        creator_contact_info = cls(
            contact_type=contact_type,
            name=name,
            email=email,
            address=address,
        )

        return creator_contact_info
