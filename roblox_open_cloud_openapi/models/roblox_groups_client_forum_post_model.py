from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_client_post_comment_model import RobloxGroupsClientPostCommentModel
    from ..models.roblox_groups_client_support_ticket_attachment_model import (
        RobloxGroupsClientSupportTicketAttachmentModel,
    )


T = TypeVar("T", bound="RobloxGroupsClientForumPostModel")


@_attrs_define
class RobloxGroupsClientForumPostModel:
    """
    Attributes:
        name_to_display (str | Unset):
        category_id (str | Unset):
        is_locked (bool | Unset):
        locked_by (int | Unset):
        is_pinned (bool | Unset):
        is_unread (bool | Unset):
        last_comment (RobloxGroupsClientPostCommentModel | Unset):
        first_comment (RobloxGroupsClientPostCommentModel | Unset):
        comment_count (int | Unset):
        notification_preference (int | Unset):
        support_ticket (RobloxGroupsClientSupportTicketAttachmentModel | Unset):
        id (str | Unset):
        group_id (int | Unset):
        name (str | Unset):
        description (str | Unset):
        channel_type (str | Unset):
        parent_channel_id (str | Unset):
        created_by (int | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        deleted_at (datetime.datetime | Unset):
        archived_at (datetime.datetime | Unset):
        archived_by (int | Unset):
        short_id (str | Unset):
        rank (int | Unset):
        is_restricted (bool | Unset):
    """

    name_to_display: str | Unset = UNSET
    category_id: str | Unset = UNSET
    is_locked: bool | Unset = UNSET
    locked_by: int | Unset = UNSET
    is_pinned: bool | Unset = UNSET
    is_unread: bool | Unset = UNSET
    last_comment: RobloxGroupsClientPostCommentModel | Unset = UNSET
    first_comment: RobloxGroupsClientPostCommentModel | Unset = UNSET
    comment_count: int | Unset = UNSET
    notification_preference: int | Unset = UNSET
    support_ticket: RobloxGroupsClientSupportTicketAttachmentModel | Unset = UNSET
    id: str | Unset = UNSET
    group_id: int | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    channel_type: str | Unset = UNSET
    parent_channel_id: str | Unset = UNSET
    created_by: int | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    archived_at: datetime.datetime | Unset = UNSET
    archived_by: int | Unset = UNSET
    short_id: str | Unset = UNSET
    rank: int | Unset = UNSET
    is_restricted: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name_to_display = self.name_to_display

        category_id = self.category_id

        is_locked = self.is_locked

        locked_by = self.locked_by

        is_pinned = self.is_pinned

        is_unread = self.is_unread

        last_comment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_comment, Unset):
            last_comment = self.last_comment.to_dict()

        first_comment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.first_comment, Unset):
            first_comment = self.first_comment.to_dict()

        comment_count = self.comment_count

        notification_preference = self.notification_preference

        support_ticket: dict[str, Any] | Unset = UNSET
        if not isinstance(self.support_ticket, Unset):
            support_ticket = self.support_ticket.to_dict()

        id = self.id

        group_id = self.group_id

        name = self.name

        description = self.description

        channel_type = self.channel_type

        parent_channel_id = self.parent_channel_id

        created_by = self.created_by

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        deleted_at: str | Unset = UNSET
        if not isinstance(self.deleted_at, Unset):
            deleted_at = self.deleted_at.isoformat()

        archived_at: str | Unset = UNSET
        if not isinstance(self.archived_at, Unset):
            archived_at = self.archived_at.isoformat()

        archived_by = self.archived_by

        short_id = self.short_id

        rank = self.rank

        is_restricted = self.is_restricted

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name_to_display is not UNSET:
            field_dict["nameToDisplay"] = name_to_display
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if is_locked is not UNSET:
            field_dict["isLocked"] = is_locked
        if locked_by is not UNSET:
            field_dict["lockedBy"] = locked_by
        if is_pinned is not UNSET:
            field_dict["isPinned"] = is_pinned
        if is_unread is not UNSET:
            field_dict["isUnread"] = is_unread
        if last_comment is not UNSET:
            field_dict["lastComment"] = last_comment
        if first_comment is not UNSET:
            field_dict["firstComment"] = first_comment
        if comment_count is not UNSET:
            field_dict["commentCount"] = comment_count
        if notification_preference is not UNSET:
            field_dict["notificationPreference"] = notification_preference
        if support_ticket is not UNSET:
            field_dict["supportTicket"] = support_ticket
        if id is not UNSET:
            field_dict["id"] = id
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if parent_channel_id is not UNSET:
            field_dict["parentChannelId"] = parent_channel_id
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if deleted_at is not UNSET:
            field_dict["deletedAt"] = deleted_at
        if archived_at is not UNSET:
            field_dict["archivedAt"] = archived_at
        if archived_by is not UNSET:
            field_dict["archivedBy"] = archived_by
        if short_id is not UNSET:
            field_dict["shortId"] = short_id
        if rank is not UNSET:
            field_dict["rank"] = rank
        if is_restricted is not UNSET:
            field_dict["isRestricted"] = is_restricted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_client_post_comment_model import RobloxGroupsClientPostCommentModel  # noqa: PLC0415
        from ..models.roblox_groups_client_support_ticket_attachment_model import (
            RobloxGroupsClientSupportTicketAttachmentModel,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name_to_display = d.pop("nameToDisplay", UNSET)

        category_id = d.pop("categoryId", UNSET)

        is_locked = d.pop("isLocked", UNSET)

        locked_by = d.pop("lockedBy", UNSET)

        is_pinned = d.pop("isPinned", UNSET)

        is_unread = d.pop("isUnread", UNSET)

        _last_comment = d.pop("lastComment", UNSET)
        last_comment: RobloxGroupsClientPostCommentModel | Unset
        if isinstance(_last_comment, Unset):
            last_comment = UNSET
        else:
            last_comment = RobloxGroupsClientPostCommentModel.from_dict(_last_comment)

        _first_comment = d.pop("firstComment", UNSET)
        first_comment: RobloxGroupsClientPostCommentModel | Unset
        if isinstance(_first_comment, Unset):
            first_comment = UNSET
        else:
            first_comment = RobloxGroupsClientPostCommentModel.from_dict(_first_comment)

        comment_count = d.pop("commentCount", UNSET)

        notification_preference = d.pop("notificationPreference", UNSET)

        _support_ticket = d.pop("supportTicket", UNSET)
        support_ticket: RobloxGroupsClientSupportTicketAttachmentModel | Unset
        if isinstance(_support_ticket, Unset):
            support_ticket = UNSET
        else:
            support_ticket = RobloxGroupsClientSupportTicketAttachmentModel.from_dict(_support_ticket)

        id = d.pop("id", UNSET)

        group_id = d.pop("groupId", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        channel_type = d.pop("channelType", UNSET)

        parent_channel_id = d.pop("parentChannelId", UNSET)

        created_by = d.pop("createdBy", UNSET)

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

        _archived_at = d.pop("archivedAt", UNSET)
        archived_at: datetime.datetime | Unset
        if isinstance(_archived_at, Unset):
            archived_at = UNSET
        else:
            archived_at = datetime.datetime.fromisoformat(_archived_at)

        archived_by = d.pop("archivedBy", UNSET)

        short_id = d.pop("shortId", UNSET)

        rank = d.pop("rank", UNSET)

        is_restricted = d.pop("isRestricted", UNSET)

        roblox_groups_client_forum_post_model = cls(
            name_to_display=name_to_display,
            category_id=category_id,
            is_locked=is_locked,
            locked_by=locked_by,
            is_pinned=is_pinned,
            is_unread=is_unread,
            last_comment=last_comment,
            first_comment=first_comment,
            comment_count=comment_count,
            notification_preference=notification_preference,
            support_ticket=support_ticket,
            id=id,
            group_id=group_id,
            name=name,
            description=description,
            channel_type=channel_type,
            parent_channel_id=parent_channel_id,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            deleted_at=deleted_at,
            archived_at=archived_at,
            archived_by=archived_by,
            short_id=short_id,
            rank=rank,
            is_restricted=is_restricted,
        )

        return roblox_groups_client_forum_post_model
