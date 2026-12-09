from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_announcement_draft_response_model import (
        RobloxGroupsApiAnnouncementDraftResponseModel,
    )
    from ..models.roblox_groups_api_announcement_response_model import RobloxGroupsApiAnnouncementResponseModel


T = TypeVar("T", bound="RobloxGroupsApiUpdateAnnouncementResponseModel")


@_attrs_define
class RobloxGroupsApiUpdateAnnouncementResponseModel:
    """The result of an edit. At most one field is set. draft is set when the caller edits a draft.
    announcement is set when the caller edits a published announcement.

        Attributes:
            draft (RobloxGroupsApiAnnouncementDraftResponseModel | Unset): An announcement draft. Only its author can see,
                edit, or publish it.
            announcement (RobloxGroupsApiAnnouncementResponseModel | Unset): A published announcement of a group.
    """

    draft: RobloxGroupsApiAnnouncementDraftResponseModel | Unset = UNSET
    announcement: RobloxGroupsApiAnnouncementResponseModel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        draft: dict[str, Any] | Unset = UNSET
        if not isinstance(self.draft, Unset):
            draft = self.draft.to_dict()

        announcement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.announcement, Unset):
            announcement = self.announcement.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if draft is not UNSET:
            field_dict["draft"] = draft
        if announcement is not UNSET:
            field_dict["announcement"] = announcement

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_announcement_draft_response_model import (
            RobloxGroupsApiAnnouncementDraftResponseModel,  # noqa: PLC0415
        )
        from ..models.roblox_groups_api_announcement_response_model import RobloxGroupsApiAnnouncementResponseModel  # noqa: PLC0415

        d = dict(src_dict)
        _draft = d.pop("draft", UNSET)
        draft: RobloxGroupsApiAnnouncementDraftResponseModel | Unset
        if isinstance(_draft, Unset):
            draft = UNSET
        else:
            draft = RobloxGroupsApiAnnouncementDraftResponseModel.from_dict(_draft)

        _announcement = d.pop("announcement", UNSET)
        announcement: RobloxGroupsApiAnnouncementResponseModel | Unset
        if isinstance(_announcement, Unset):
            announcement = UNSET
        else:
            announcement = RobloxGroupsApiAnnouncementResponseModel.from_dict(_announcement)

        roblox_groups_api_update_announcement_response_model = cls(
            draft=draft,
            announcement=announcement,
        )

        return roblox_groups_api_update_announcement_response_model
