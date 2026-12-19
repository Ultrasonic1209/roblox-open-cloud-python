from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.notification_preference_status import NotificationPreferenceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationChannelPreferences")


@_attrs_define
class NotificationChannelPreferences:
    """Details on all the channels the Notification type is supported for.

    Attributes:
        notification_channel (str | Unset):
        status (NotificationPreferenceStatus | Unset):  From Sendr
            import "roblox/sendr/notificationspreferencesservice/v1/notifications_preferences_service.proto";
    """

    notification_channel: str | Unset = UNSET
    status: NotificationPreferenceStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        notification_channel = self.notification_channel

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notification_channel is not UNSET:
            field_dict["notificationChannel"] = notification_channel
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        notification_channel = d.pop("notificationChannel", UNSET)

        _status = d.pop("status", UNSET)
        status: NotificationPreferenceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = NotificationPreferenceStatus(_status)

        notification_channel_preferences = cls(
            notification_channel=notification_channel,
            status=status,
        )

        return notification_channel_preferences
