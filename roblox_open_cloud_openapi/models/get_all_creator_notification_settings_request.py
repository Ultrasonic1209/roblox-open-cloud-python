from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAllCreatorNotificationSettingsRequest")


@_attrs_define
class GetAllCreatorNotificationSettingsRequest:
    """Sendr notifications
    Request object to get all Creator Notifications settings from Creator Hub.

        Attributes:
            user_id (int | Unset): Uniquely identify the user.
            notification_channels (list[str] | Unset): The channels on which the supported categories are to be sent
                If not set. Choose the default from settings.
    """

    user_id: int | Unset = UNSET
    notification_channels: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        notification_channels: list[str] | Unset = UNSET
        if not isinstance(self.notification_channels, Unset):
            notification_channels = self.notification_channels

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if notification_channels is not UNSET:
            field_dict["notificationChannels"] = notification_channels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("userId", UNSET)

        notification_channels = cast(list[str], d.pop("notificationChannels", UNSET))

        get_all_creator_notification_settings_request = cls(
            user_id=user_id,
            notification_channels=notification_channels,
        )

        return get_all_creator_notification_settings_request
