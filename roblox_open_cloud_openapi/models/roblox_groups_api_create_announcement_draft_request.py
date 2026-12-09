from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiCreateAnnouncementDraftRequest")


@_attrs_define
class RobloxGroupsApiCreateAnnouncementDraftRequest:
    """A request model for creating an announcement draft.

    Attributes:
        title (str | Unset): The title of the announcement: 3 to 130 characters.
        content (str | Unset): The text of the announcement, in plain text: 3 to 1000 characters. Not needed when slate
            is
            set and rich text is on for the group.
        slate (str | Unset): Optional. The text of the announcement as rich text, in Slate JSON. Returns 400 when rich
            text
            is off for the group. Use content then.
        asset_id (int | Unset): Optional. The asset ID of an image to show with the announcement. It must be an Image
            asset
            that the caller created. Upload it with the Assets API first.
        form_id (int | Unset): Optional. The ID of a poll to attach. The poll must belong to this group. Returns 400
            when it does not.
    """

    title: str | Unset = UNSET
    content: str | Unset = UNSET
    slate: str | Unset = UNSET
    asset_id: int | Unset = UNSET
    form_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        content = self.content

        slate = self.slate

        asset_id = self.asset_id

        form_id = self.form_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if content is not UNSET:
            field_dict["content"] = content
        if slate is not UNSET:
            field_dict["slate"] = slate
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if form_id is not UNSET:
            field_dict["formId"] = form_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        content = d.pop("content", UNSET)

        slate = d.pop("slate", UNSET)

        asset_id = d.pop("assetId", UNSET)

        form_id = d.pop("formId", UNSET)

        roblox_groups_api_create_announcement_draft_request = cls(
            title=title,
            content=content,
            slate=slate,
            asset_id=asset_id,
            form_id=form_id,
        )

        return roblox_groups_api_create_announcement_draft_request
