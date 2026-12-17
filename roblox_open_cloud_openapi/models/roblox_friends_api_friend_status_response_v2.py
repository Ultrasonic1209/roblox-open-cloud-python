from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_friends_api_friend_status_response_v2_status import RobloxFriendsApiFriendStatusResponseV2Status
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxFriendsApiFriendStatusResponseV2")


@_attrs_define
class RobloxFriendsApiFriendStatusResponseV2:
    """The friendship status response model.

    Attributes:
        status (RobloxFriendsApiFriendStatusResponseV2Status | Unset): The friendship status. ['Ineligible' = 0,
            'NotFriends' = 1, 'Friends' = 2, 'RequestSent' = 3, 'RequestReceived' = 4]
    """

    status: RobloxFriendsApiFriendStatusResponseV2Status | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: RobloxFriendsApiFriendStatusResponseV2Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxFriendsApiFriendStatusResponseV2Status(_status)

        roblox_friends_api_friend_status_response_v2 = cls(
            status=status,
        )

        return roblox_friends_api_friend_status_response_v2
