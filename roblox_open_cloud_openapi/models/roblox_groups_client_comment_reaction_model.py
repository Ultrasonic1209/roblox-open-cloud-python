from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientCommentReactionModel")


@_attrs_define
class RobloxGroupsClientCommentReactionModel:
    """
    Attributes:
        emote_id (str | Unset):
        reaction_count (int | Unset):
        has_user_applied_reaction (bool | Unset):
        are_reaction_counts_visible (bool | Unset):
    """

    emote_id: str | Unset = UNSET
    reaction_count: int | Unset = UNSET
    has_user_applied_reaction: bool | Unset = UNSET
    are_reaction_counts_visible: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emote_id = self.emote_id

        reaction_count = self.reaction_count

        has_user_applied_reaction = self.has_user_applied_reaction

        are_reaction_counts_visible = self.are_reaction_counts_visible

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emote_id is not UNSET:
            field_dict["emoteId"] = emote_id
        if reaction_count is not UNSET:
            field_dict["reactionCount"] = reaction_count
        if has_user_applied_reaction is not UNSET:
            field_dict["hasUserAppliedReaction"] = has_user_applied_reaction
        if are_reaction_counts_visible is not UNSET:
            field_dict["areReactionCountsVisible"] = are_reaction_counts_visible

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        emote_id = d.pop("emoteId", UNSET)

        reaction_count = d.pop("reactionCount", UNSET)

        has_user_applied_reaction = d.pop("hasUserAppliedReaction", UNSET)

        are_reaction_counts_visible = d.pop("areReactionCountsVisible", UNSET)

        roblox_groups_client_comment_reaction_model = cls(
            emote_id=emote_id,
            reaction_count=reaction_count,
            has_user_applied_reaction=has_user_applied_reaction,
            are_reaction_counts_visible=are_reaction_counts_visible,
        )

        return roblox_groups_client_comment_reaction_model
