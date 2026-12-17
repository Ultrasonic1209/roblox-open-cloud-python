from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxFriendsApiThumbnailEntities")


@_attrs_define
class RobloxFriendsApiThumbnailEntities:
    """A response model representing a thumbnail entity.

    Attributes:
        avatar_image_url (str | Unset): The url for the headshot of the avatar
        headshot_image_url (str | Unset): The url for the headshot of the avatar
        has_profile_frame (bool | Unset): Whether the headshot thumbnail actually has a profile frame applied.
            Only meaningful when includeProfileFrame was requested; a frame is not guaranteed.
    """

    avatar_image_url: str | Unset = UNSET
    headshot_image_url: str | Unset = UNSET
    has_profile_frame: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        avatar_image_url = self.avatar_image_url

        headshot_image_url = self.headshot_image_url

        has_profile_frame = self.has_profile_frame

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if avatar_image_url is not UNSET:
            field_dict["avatarImageUrl"] = avatar_image_url
        if headshot_image_url is not UNSET:
            field_dict["headshotImageUrl"] = headshot_image_url
        if has_profile_frame is not UNSET:
            field_dict["hasProfileFrame"] = has_profile_frame

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        avatar_image_url = d.pop("avatarImageUrl", UNSET)

        headshot_image_url = d.pop("headshotImageUrl", UNSET)

        has_profile_frame = d.pop("hasProfileFrame", UNSET)

        roblox_friends_api_thumbnail_entities = cls(
            avatar_image_url=avatar_image_url,
            headshot_image_url=headshot_image_url,
            has_profile_frame=has_profile_frame,
        )

        return roblox_friends_api_thumbnail_entities
