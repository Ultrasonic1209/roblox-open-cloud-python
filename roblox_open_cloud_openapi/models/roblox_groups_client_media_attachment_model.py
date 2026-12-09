from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_client_media_attachment_model_type import RobloxGroupsClientMediaAttachmentModelType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientMediaAttachmentModel")


@_attrs_define
class RobloxGroupsClientMediaAttachmentModel:
    """
    Attributes:
        asset_id (int):
        is_reviewed (bool):
        is_approved (bool):
        type_ (RobloxGroupsClientMediaAttachmentModelType | Unset):  ['Media' = 0, 'CustomForm' = 1, 'SupportTicket' =
            2]
    """

    asset_id: int
    is_reviewed: bool
    is_approved: bool
    type_: RobloxGroupsClientMediaAttachmentModelType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        is_reviewed = self.is_reviewed

        is_approved = self.is_approved

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assetId": asset_id,
                "isReviewed": is_reviewed,
                "isApproved": is_approved,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("assetId")

        is_reviewed = d.pop("isReviewed")

        is_approved = d.pop("isApproved")

        _type_ = d.pop("type", UNSET)
        type_: RobloxGroupsClientMediaAttachmentModelType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RobloxGroupsClientMediaAttachmentModelType(_type_)

        roblox_groups_client_media_attachment_model = cls(
            asset_id=asset_id,
            is_reviewed=is_reviewed,
            is_approved=is_approved,
            type_=type_,
        )

        return roblox_groups_client_media_attachment_model
