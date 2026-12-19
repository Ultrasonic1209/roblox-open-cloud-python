from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_client_comment_content_model import RobloxGroupsClientCommentContentModel
    from ..models.roblox_groups_client_comment_creator_info_model import RobloxGroupsClientCommentCreatorInfoModel
    from ..models.roblox_groups_client_comment_reaction_model import RobloxGroupsClientCommentReactionModel
    from ..models.roblox_groups_client_get_post_comments_response import RobloxGroupsClientGetPostCommentsResponse
    from ..models.roblox_groups_client_media_attachment_model import RobloxGroupsClientMediaAttachmentModel


T = TypeVar("T", bound="RobloxGroupsClientPostCommentModel")


@_attrs_define
class RobloxGroupsClientPostCommentModel:
    """
    Attributes:
        id (str | Unset):
        parent_id (str | Unset):
        content (RobloxGroupsClientCommentContentModel | Unset):
        content_to_display (RobloxGroupsClientCommentContentModel | Unset):
        created_by (int | Unset):
        creator_display_name (str | Unset):
        creator_info (RobloxGroupsClientCommentCreatorInfoModel | Unset):
        created_at (datetime.datetime | Unset):
        updated_at (datetime.datetime | Unset):
        deleted_at (datetime.datetime | Unset):
        thread_id (str | Unset):
        reactions (list[RobloxGroupsClientCommentReactionModel] | Unset):
        thread_comment_count (int | Unset):
        thread_comments (RobloxGroupsClientGetPostCommentsResponse | Unset):
        is_concealed (bool | Unset):
        media_attachments (list[RobloxGroupsClientMediaAttachmentModel] | Unset):
    """

    id: str | Unset = UNSET
    parent_id: str | Unset = UNSET
    content: RobloxGroupsClientCommentContentModel | Unset = UNSET
    content_to_display: RobloxGroupsClientCommentContentModel | Unset = UNSET
    created_by: int | Unset = UNSET
    creator_display_name: str | Unset = UNSET
    creator_info: RobloxGroupsClientCommentCreatorInfoModel | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    thread_id: str | Unset = UNSET
    reactions: list[RobloxGroupsClientCommentReactionModel] | Unset = UNSET
    thread_comment_count: int | Unset = UNSET
    thread_comments: RobloxGroupsClientGetPostCommentsResponse | Unset = UNSET
    is_concealed: bool | Unset = UNSET
    media_attachments: list[RobloxGroupsClientMediaAttachmentModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent_id = self.parent_id

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        content_to_display: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content_to_display, Unset):
            content_to_display = self.content_to_display.to_dict()

        created_by = self.created_by

        creator_display_name = self.creator_display_name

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

        thread_id = self.thread_id

        reactions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reactions, Unset):
            reactions = []
            for reactions_item_data in self.reactions:
                reactions_item = reactions_item_data.to_dict()
                reactions.append(reactions_item)

        thread_comment_count = self.thread_comment_count

        thread_comments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.thread_comments, Unset):
            thread_comments = self.thread_comments.to_dict()

        is_concealed = self.is_concealed

        media_attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.media_attachments, Unset):
            media_attachments = []
            for media_attachments_item_data in self.media_attachments:
                media_attachments_item = media_attachments_item_data.to_dict()
                media_attachments.append(media_attachments_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if content is not UNSET:
            field_dict["content"] = content
        if content_to_display is not UNSET:
            field_dict["contentToDisplay"] = content_to_display
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if creator_display_name is not UNSET:
            field_dict["creatorDisplayName"] = creator_display_name
        if creator_info is not UNSET:
            field_dict["creatorInfo"] = creator_info
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if deleted_at is not UNSET:
            field_dict["deletedAt"] = deleted_at
        if thread_id is not UNSET:
            field_dict["threadId"] = thread_id
        if reactions is not UNSET:
            field_dict["reactions"] = reactions
        if thread_comment_count is not UNSET:
            field_dict["threadCommentCount"] = thread_comment_count
        if thread_comments is not UNSET:
            field_dict["threadComments"] = thread_comments
        if is_concealed is not UNSET:
            field_dict["isConcealed"] = is_concealed
        if media_attachments is not UNSET:
            field_dict["mediaAttachments"] = media_attachments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_client_comment_content_model import RobloxGroupsClientCommentContentModel  # noqa: PLC0415
        from ..models.roblox_groups_client_comment_creator_info_model import RobloxGroupsClientCommentCreatorInfoModel  # noqa: PLC0415
        from ..models.roblox_groups_client_comment_reaction_model import RobloxGroupsClientCommentReactionModel  # noqa: PLC0415
        from ..models.roblox_groups_client_get_post_comments_response import RobloxGroupsClientGetPostCommentsResponse  # noqa: PLC0415
        from ..models.roblox_groups_client_media_attachment_model import RobloxGroupsClientMediaAttachmentModel  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        parent_id = d.pop("parentId", UNSET)

        _content = d.pop("content", UNSET)
        content: RobloxGroupsClientCommentContentModel | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = RobloxGroupsClientCommentContentModel.from_dict(_content)

        _content_to_display = d.pop("contentToDisplay", UNSET)
        content_to_display: RobloxGroupsClientCommentContentModel | Unset
        if isinstance(_content_to_display, Unset):
            content_to_display = UNSET
        else:
            content_to_display = RobloxGroupsClientCommentContentModel.from_dict(_content_to_display)

        created_by = d.pop("createdBy", UNSET)

        creator_display_name = d.pop("creatorDisplayName", UNSET)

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

        thread_id = d.pop("threadId", UNSET)

        _reactions = d.pop("reactions", UNSET)
        reactions: list[RobloxGroupsClientCommentReactionModel] | Unset = UNSET
        if _reactions is not UNSET:
            reactions = []
            for reactions_item_data in _reactions:
                reactions_item = RobloxGroupsClientCommentReactionModel.from_dict(reactions_item_data)

                reactions.append(reactions_item)

        thread_comment_count = d.pop("threadCommentCount", UNSET)

        _thread_comments = d.pop("threadComments", UNSET)
        thread_comments: RobloxGroupsClientGetPostCommentsResponse | Unset
        if isinstance(_thread_comments, Unset):
            thread_comments = UNSET
        else:
            thread_comments = RobloxGroupsClientGetPostCommentsResponse.from_dict(_thread_comments)

        is_concealed = d.pop("isConcealed", UNSET)

        _media_attachments = d.pop("mediaAttachments", UNSET)
        media_attachments: list[RobloxGroupsClientMediaAttachmentModel] | Unset = UNSET
        if _media_attachments is not UNSET:
            media_attachments = []
            for media_attachments_item_data in _media_attachments:
                media_attachments_item = RobloxGroupsClientMediaAttachmentModel.from_dict(media_attachments_item_data)

                media_attachments.append(media_attachments_item)

        roblox_groups_client_post_comment_model = cls(
            id=id,
            parent_id=parent_id,
            content=content,
            content_to_display=content_to_display,
            created_by=created_by,
            creator_display_name=creator_display_name,
            creator_info=creator_info,
            created_at=created_at,
            updated_at=updated_at,
            deleted_at=deleted_at,
            thread_id=thread_id,
            reactions=reactions,
            thread_comment_count=thread_comment_count,
            thread_comments=thread_comments,
            is_concealed=is_concealed,
            media_attachments=media_attachments,
        )

        return roblox_groups_client_post_comment_model
