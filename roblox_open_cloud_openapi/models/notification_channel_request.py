from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NotificationChannelRequest")


@_attrs_define
class NotificationChannelRequest:
    """Request for marking all notifications in a channel as read.

    Attributes:
        notification_channel (int): The notification channel to update.
    """

    notification_channel: int

    def to_dict(self) -> dict[str, Any]:
        notification_channel = self.notification_channel

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "notification-channel": notification_channel,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        notification_channel = d.pop("notification-channel")

        notification_channel_request = cls(
            notification_channel=notification_channel,
        )

        return notification_channel_request
