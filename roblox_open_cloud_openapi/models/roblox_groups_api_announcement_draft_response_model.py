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
    from ..models.roblox_groups_client_draft_metadata_model import RobloxGroupsClientDraftMetadataModel


T = TypeVar("T", bound="RobloxGroupsApiAnnouncementDraftResponseModel")


@_attrs_define
class RobloxGroupsApiAnnouncementDraftResponseModel:
    """An announcement draft. Only its author can see, edit, or publish it.

    Attributes:
        id (str | Unset): The ID of the draft. Use it to publish or edit the draft.
        name (str | Unset): The title of the draft.
        draft_metadata (RobloxGroupsClientDraftMetadataModel | Unset):
        created_by (int | Unset): The user ID of the author.
        creator_info (RobloxGroupsClientCommentCreatorInfoModel | Unset):
        created_at (datetime.datetime | Unset): When the draft was created (UTC).
        updated_at (datetime.datetime | Unset): When the draft was last edited (UTC).
        deleted_at (datetime.datetime | Unset): Always null. Drafts cannot be deleted.
        message (RobloxGroupsApiAnnouncementMessageResponseModel | Unset): The body of an announcement: its text, image,
            and reactions.
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    draft_metadata: RobloxGroupsClientDraftMetadataModel | Unset = UNSET
    created_by: int | Unset = UNSET
    creator_info: RobloxGroupsClientCommentCreatorInfoModel | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    deleted_at: datetime.datetime | Unset = UNSET
    message: RobloxGroupsApiAnnouncementMessageResponseModel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        draft_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.draft_metadata, Unset):
            draft_metadata = self.draft_metadata.to_dict()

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if draft_metadata is not UNSET:
            field_dict["draftMetadata"] = draft_metadata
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_announcement_message_response_model import (
            RobloxGroupsApiAnnouncementMessageResponseModel,  # noqa: PLC0415
        )
        from ..models.roblox_groups_client_comment_creator_info_model import RobloxGroupsClientCommentCreatorInfoModel  # noqa: PLC0415
        from ..models.roblox_groups_client_draft_metadata_model import RobloxGroupsClientDraftMetadataModel  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _draft_metadata = d.pop("draftMetadata", UNSET)
        draft_metadata: RobloxGroupsClientDraftMetadataModel | Unset
        if isinstance(_draft_metadata, Unset):
            draft_metadata = UNSET
        else:
            draft_metadata = RobloxGroupsClientDraftMetadataModel.from_dict(_draft_metadata)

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

        roblox_groups_api_announcement_draft_response_model = cls(
            id=id,
            name=name,
            draft_metadata=draft_metadata,
            created_by=created_by,
            creator_info=creator_info,
            created_at=created_at,
            updated_at=updated_at,
            deleted_at=deleted_at,
            message=message,
        )

        return roblox_groups_api_announcement_draft_response_model
