from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.notification_preference_status import NotificationPreferenceStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_channel_preferences import NotificationChannelPreferences


T = TypeVar("T", bound="CreatorNotification")


@_attrs_define
class CreatorNotification:
    """A Notification and it's status.

    Attributes:
        notification_type (str | Unset):
        status (NotificationPreferenceStatus | Unset):  From Sendr
            import "roblox/sendr/notificationspreferencesservice/v1/notifications_preferences_service.proto";
        localized_notification_type_name (str | Unset):
        localized_notification_type_description (str | Unset):
        notification_channel_preferences (list[NotificationChannelPreferences] | Unset): Contains only the channels
            supported by Creator
    """

    notification_type: str | Unset = UNSET
    status: NotificationPreferenceStatus | Unset = UNSET
    localized_notification_type_name: str | Unset = UNSET
    localized_notification_type_description: str | Unset = UNSET
    notification_channel_preferences: list[NotificationChannelPreferences] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        notification_type = self.notification_type

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        localized_notification_type_name = self.localized_notification_type_name

        localized_notification_type_description = self.localized_notification_type_description

        notification_channel_preferences: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notification_channel_preferences, Unset):
            notification_channel_preferences = []
            for notification_channel_preferences_item_data in self.notification_channel_preferences:
                notification_channel_preferences_item = notification_channel_preferences_item_data.to_dict()
                notification_channel_preferences.append(notification_channel_preferences_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notification_type is not UNSET:
            field_dict["notificationType"] = notification_type
        if status is not UNSET:
            field_dict["status"] = status
        if localized_notification_type_name is not UNSET:
            field_dict["localizedNotificationTypeName"] = localized_notification_type_name
        if localized_notification_type_description is not UNSET:
            field_dict["localizedNotificationTypeDescription"] = localized_notification_type_description
        if notification_channel_preferences is not UNSET:
            field_dict["notificationChannelPreferences"] = notification_channel_preferences

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_channel_preferences import NotificationChannelPreferences  # noqa: PLC0415

        d = dict(src_dict)
        notification_type = d.pop("notificationType", UNSET)

        _status = d.pop("status", UNSET)
        status: NotificationPreferenceStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = NotificationPreferenceStatus(_status)

        localized_notification_type_name = d.pop("localizedNotificationTypeName", UNSET)

        localized_notification_type_description = d.pop("localizedNotificationTypeDescription", UNSET)

        _notification_channel_preferences = d.pop("notificationChannelPreferences", UNSET)
        notification_channel_preferences: list[NotificationChannelPreferences] | Unset = UNSET
        if _notification_channel_preferences is not UNSET:
            notification_channel_preferences = []
            for notification_channel_preferences_item_data in _notification_channel_preferences:
                notification_channel_preferences_item = NotificationChannelPreferences.from_dict(
                    notification_channel_preferences_item_data
                )

                notification_channel_preferences.append(notification_channel_preferences_item)

        creator_notification = cls(
            notification_type=notification_type,
            status=status,
            localized_notification_type_name=localized_notification_type_name,
            localized_notification_type_description=localized_notification_type_description,
            notification_channel_preferences=notification_channel_preferences,
        )

        return creator_notification
