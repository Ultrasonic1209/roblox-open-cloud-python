from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_client_forum_category_model_moderation_type import (
    RobloxGroupsClientForumCategoryModelModerationType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientForumCategoryModel")


@_attrs_define
class RobloxGroupsClientForumCategoryModel:
    """
    Attributes:
        moderation_type (RobloxGroupsClientForumCategoryModelModerationType | Unset):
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

    moderation_type: RobloxGroupsClientForumCategoryModelModerationType | Unset = UNSET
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
        moderation_type: int | Unset = UNSET
        if not isinstance(self.moderation_type, Unset):
            moderation_type = self.moderation_type.value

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
        if moderation_type is not UNSET:
            field_dict["moderationType"] = moderation_type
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
        d = dict(src_dict)
        _moderation_type = d.pop("moderationType", UNSET)
        moderation_type: RobloxGroupsClientForumCategoryModelModerationType | Unset
        if isinstance(_moderation_type, Unset):
            moderation_type = UNSET
        else:
            moderation_type = RobloxGroupsClientForumCategoryModelModerationType(_moderation_type)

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

        roblox_groups_client_forum_category_model = cls(
            moderation_type=moderation_type,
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

        return roblox_groups_client_forum_category_model
