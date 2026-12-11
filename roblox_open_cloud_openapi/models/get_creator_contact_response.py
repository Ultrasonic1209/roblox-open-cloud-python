from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_contact_info import CreatorContactInfo


T = TypeVar("T", bound="GetCreatorContactResponse")


@_attrs_define
class GetCreatorContactResponse:
    """
    Attributes:
        creator_contact (CreatorContactInfo | None | Unset):
    """

    creator_contact: CreatorContactInfo | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_contact_info import CreatorContactInfo  # noqa: PLC0415

        creator_contact: dict[str, Any] | None | Unset
        if isinstance(self.creator_contact, Unset):
            creator_contact = UNSET
        elif isinstance(self.creator_contact, CreatorContactInfo):
            creator_contact = self.creator_contact.to_dict()
        else:
            creator_contact = self.creator_contact

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if creator_contact is not UNSET:
            field_dict["creatorContact"] = creator_contact

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_contact_info import CreatorContactInfo  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_creator_contact(data: object) -> CreatorContactInfo | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_contact_type_1 = CreatorContactInfo.from_dict(data)

                return creator_contact_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorContactInfo | None | Unset, data)

        creator_contact = _parse_creator_contact(d.pop("creatorContact", UNSET))

        get_creator_contact_response = cls(
            creator_contact=creator_contact,
        )

        return get_creator_contact_response
