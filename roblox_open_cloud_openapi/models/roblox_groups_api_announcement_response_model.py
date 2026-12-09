from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_announcement_message_response_model import (
        RobloxGroupsApiAnnouncementMessageResponseModel,
    )
    from ..models.roblox_groups_client_comment_creator_info_model import RobloxGroupsClientCommentCreatorInfoModel


T = TypeVar("T", bound="RobloxGroupsApiAnnouncementResponseModel")


@_attrs_define
class RobloxGroupsApiAnnouncementResponseModel:
    """A published announcement of a group.

    Attributes:
        id (str | Unset): The ID of the announcement.
        name (str | Unset): The title of the announcement.
        group_id (int | Unset): The ID of the group.
        created_by (int | Unset): The user ID of the author.
        creator_info (RobloxGroupsClientCommentCreatorInfoModel | Unset):
        created_at (datetime.datetime | Unset): When the announcement was published (UTC).
        updated_at (datetime.datetime | Unset): When the announcement was last edited (UTC).
        deleted_at (datetime.datetime | Unset): Always null. Deleted announcements are not returned.
        message (RobloxGroupsApiAnnouncementMessageResponseModel | Unset): The body of an announcement: its text, image,
            and reactions.
        short_id (str | Unset): A short ID for links to the announcement.
        is_unread (bool | Unset): Whether the caller has not read the announcement yet.
        name_to_display (str | Unset): The title to show the caller, translated when a translation is available.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    group_id: int | Unset = UNSET
    created_by: int | Unset = UNSET
    creator_info: RobloxGroupsClientCommentCreatorInfoModel | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    message: RobloxGroupsApiAnnouncementMessageResponseModel | Unset = UNSET
    short_id: str | Unset = UNSET
    is_unread: bool | Unset = UNSET
    name_to_display: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        group_id = self.group_id

        created_by = self.created_by

        creator_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.creator_info, Unset):
            creator_info = self.creator_info.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        message: dict[str, Any] | Unset = UNSET
        if not isinstance(self.message, Unset):
            message = self.message.to_dict()

        short_id = self.short_id

        is_unread = self.is_unread

        name_to_display = self.name_to_display

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if creator_info is not UNSET:
            field_dict["creatorInfo"] = creator_info
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if deleted_at is not UNSET:
            field_dict["deletedAt"] = deleted_at
        if message is not UNSET:
            field_dict["message"] = message
        if short_id is not UNSET:
            field_dict["shortId"] = short_id
        if is_unread is not UNSET:
            field_dict["isUnread"] = is_unread
        if name_to_display is not UNSET:
            field_dict["nameToDisplay"] = name_to_display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_announcement_message_response_model import (
            RobloxGroupsApiAnnouncementMessageResponseModel,  # noqa: PLC0415
        )
        from ..models.roblox_groups_client_comment_creator_info_model import RobloxGroupsClientCommentCreatorInfoModel  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        group_id = d.pop("groupId", UNSET)

        created_by = d.pop("createdBy", UNSET)

        _creator_info = d.pop("creatorInfo", UNSET)
        creator_info: RobloxGroupsClientCommentCreatorInfoModel | Unset
        if isinstance(_creator_info, Unset):
            creator_info = UNSET
        else:
            creator_info = RobloxGroupsClientCommentCreatorInfoModel.from_dict(_creator_info)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        _deleted_at = d.pop("deletedAt", UNSET)
        deleted_at: datetime.datetime | Unset
        if isinstance(_deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = datetime.datetime.fromisoformat(_deleted_at)

        _message = d.pop("message", UNSET)
        message: RobloxGroupsApiAnnouncementMessageResponseModel | Unset
        if isinstance(_message, Unset):
            message = UNSET
        else:
            message = RobloxGroupsApiAnnouncementMessageResponseModel.from_dict(_message)

        short_id = d.pop("shortId", UNSET)

        is_unread = d.pop("isUnread", UNSET)

        name_to_display = d.pop("nameToDisplay", UNSET)

        roblox_groups_api_announcement_response_model = cls(
            id=id,
            name=name,
            group_id=group_id,
            created_by=created_by,
            creator_info=creator_info,
            created_at=created_at,
            updated_at=updated_at,
            deleted_at=deleted_at,
            message=message,
            short_id=short_id,
            is_unread=is_unread,
            name_to_display=name_to_display,
        )

        return roblox_groups_api_announcement_response_model
