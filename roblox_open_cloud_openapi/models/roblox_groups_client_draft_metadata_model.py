from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_client_draft_metadata_model_state import RobloxGroupsClientDraftMetadataModelState

T = TypeVar("T", bound="RobloxGroupsClientDraftMetadataModel")


@_attrs_define
class RobloxGroupsClientDraftMetadataModel:
    """
    Attributes:
        group_id (int):
        parent_channel_id (str):
        state (RobloxGroupsClientDraftMetadataModelState):  ['Invalid' = 0, 'PendingReview' = 1, 'Approved' = 2,
            'AssetRejected' = 3]
        moderation_reason (str):
        state_updated_at (datetime.datetime):
    """

    group_id: int
    parent_channel_id: str
    state: RobloxGroupsClientDraftMetadataModelState
    moderation_reason: str
    state_updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        group_id = self.group_id

        parent_channel_id = self.parent_channel_id

        state = self.state.value

        moderation_reason = self.moderation_reason

        state_updated_at = self.state_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "groupId": group_id,
                "parentChannelId": parent_channel_id,
                "state": state,
                "moderationReason": moderation_reason,
                "stateUpdatedAt": state_updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        group_id = d.pop("groupId")

        parent_channel_id = d.pop("parentChannelId")

        state = RobloxGroupsClientDraftMetadataModelState(d.pop("state"))

        moderation_reason = d.pop("moderationReason")

        state_updated_at = datetime.datetime.fromisoformat(d.pop("stateUpdatedAt"))

        roblox_groups_client_draft_metadata_model = cls(
            group_id=group_id,
            parent_channel_id=parent_channel_id,
            state=state,
            moderation_reason=moderation_reason,
            state_updated_at=state_updated_at,
        )

        return roblox_groups_client_draft_metadata_model
