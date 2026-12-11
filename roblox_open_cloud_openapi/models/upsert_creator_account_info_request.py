from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.brand_platform_api_creator_type import BrandPlatformApiCreatorType

if TYPE_CHECKING:
    from ..models.creator_account_info import CreatorAccountInfo


T = TypeVar("T", bound="UpsertCreatorAccountInfoRequest")


@_attrs_define
class UpsertCreatorAccountInfoRequest:
    """
    Attributes:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        account_info (CreatorAccountInfo):
    """

    creator_type: BrandPlatformApiCreatorType
    creator_id: str
    account_info: CreatorAccountInfo

    def to_dict(self) -> dict[str, Any]:
        creator_type = self.creator_type.value

        creator_id = self.creator_id

        account_info = self.account_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorType": creator_type,
                "creatorId": creator_id,
                "accountInfo": account_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_account_info import CreatorAccountInfo  # noqa: PLC0415

        d = dict(src_dict)
        creator_type = BrandPlatformApiCreatorType(d.pop("creatorType"))

        creator_id = d.pop("creatorId")

        account_info = CreatorAccountInfo.from_dict(d.pop("accountInfo"))

        upsert_creator_account_info_request = cls(
            creator_type=creator_type,
            creator_id=creator_id,
            account_info=account_info,
        )

        return upsert_creator_account_info_request
