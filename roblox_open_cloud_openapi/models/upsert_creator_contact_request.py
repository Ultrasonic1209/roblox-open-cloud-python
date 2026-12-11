from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.brand_platform_api_creator_type import BrandPlatformApiCreatorType

if TYPE_CHECKING:
    from ..models.creator_contact_info import CreatorContactInfo


T = TypeVar("T", bound="UpsertCreatorContactRequest")


@_attrs_define
class UpsertCreatorContactRequest:
    """
    Attributes:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        contact_info (CreatorContactInfo):
    """

    creator_type: BrandPlatformApiCreatorType
    creator_id: str
    contact_info: CreatorContactInfo

    def to_dict(self) -> dict[str, Any]:
        creator_type = self.creator_type.value

        creator_id = self.creator_id

        contact_info = self.contact_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorType": creator_type,
                "creatorId": creator_id,
                "contactInfo": contact_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_contact_info import CreatorContactInfo  # noqa: PLC0415

        d = dict(src_dict)
        creator_type = BrandPlatformApiCreatorType(d.pop("creatorType"))

        creator_id = d.pop("creatorId")

        contact_info = CreatorContactInfo.from_dict(d.pop("contactInfo"))

        upsert_creator_contact_request = cls(
            creator_type=creator_type,
            creator_id=creator_id,
            contact_info=contact_info,
        )

        return upsert_creator_contact_request
