from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxFriendsApiModelsResponseScopedFriendResponse")


@_attrs_define
class RobloxFriendsApiModelsResponseScopedFriendResponse:
    """A response model representing friend information

    Attributes:
        id (str | Unset): A scoped Roblox user identifier of the form `U{codecVersion}.{base64UrlId}`, where
            `base64UrlId` is the unpadded base64url encoding of 17 bytes (1-byte domain type, 8-byte domain ID, 8-byte
            effective user ID). Example: U1.AQAAAAAAAAcaAAAAAAAAAAE.
        has_verified_badge (bool | Unset): The friend's verified badge status.
    """

    id: str | Unset = UNSET
    has_verified_badge: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        has_verified_badge = self.has_verified_badge

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if has_verified_badge is not UNSET:
            field_dict["hasVerifiedBadge"] = has_verified_badge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        has_verified_badge = d.pop("hasVerifiedBadge", UNSET)

        roblox_friends_api_models_response_scoped_friend_response = cls(
            id=id,
            has_verified_badge=has_verified_badge,
        )

        return roblox_friends_api_models_response_scoped_friend_response
