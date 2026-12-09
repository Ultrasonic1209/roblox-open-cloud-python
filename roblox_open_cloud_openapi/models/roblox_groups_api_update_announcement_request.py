from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsApiUpdateAnnouncementRequest")


@_attrs_define
class RobloxGroupsApiUpdateAnnouncementRequest:
    """A request model for updating an announcement (draft or published).

    Attributes:
        title (str | Unset): The new title: 3 to 130 characters. Drafts only. The title of a published announcement
            cannot
            change. Omit it to keep the current title.
        content (str | Unset): The new text, in plain text: 3 to 1000 characters. Omit it to keep the current text.
        slate (str | Unset): The new text as rich text, in Slate JSON. Omit it to keep the current text. Returns 400
            when
            rich text is off for the group. Use content then.
        asset_id (int | Unset): The asset ID of a new image. It must be an Image asset that the caller created. 0
            removes the
            image. Omit it to keep the current image.
        form_id (int | Unset): The ID of a poll to attach. 0 removes the poll. Omit it to keep the current poll. The
            poll
            must belong to this group. Returns 400 when it does not.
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

        roblox_groups_api_update_announcement_request = cls(
            title=title,
            content=content,
            slate=slate,
            asset_id=asset_id,
            form_id=form_id,
        )

        return roblox_groups_api_update_announcement_request
