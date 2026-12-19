from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_notification import CreatorNotification


T = TypeVar("T", bound="CreatorNotificationCategory")


@_attrs_define
class CreatorNotificationCategory:
    """A category which contains a set of Notifications.

    Attributes:
        notification_category_name (str | Unset):
        localized_notification_category_name (str | Unset):
        notifications (list[CreatorNotification] | Unset):
    """

    notification_category_name: str | Unset = UNSET
    localized_notification_category_name: str | Unset = UNSET
    notifications: list[CreatorNotification] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        notification_category_name = self.notification_category_name

        localized_notification_category_name = self.localized_notification_category_name

        notifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = []
            for notifications_item_data in self.notifications:
                notifications_item = notifications_item_data.to_dict()
                notifications.append(notifications_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notification_category_name is not UNSET:
            field_dict["notificationCategoryName"] = notification_category_name
        if localized_notification_category_name is not UNSET:
            field_dict["localizedNotificationCategoryName"] = localized_notification_category_name
        if notifications is not UNSET:
            field_dict["notifications"] = notifications

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_notification import CreatorNotification  # noqa: PLC0415

        d = dict(src_dict)
        notification_category_name = d.pop("notificationCategoryName", UNSET)

        localized_notification_category_name = d.pop("localizedNotificationCategoryName", UNSET)

        _notifications = d.pop("notifications", UNSET)
        notifications: list[CreatorNotification] | Unset = UNSET
        if _notifications is not UNSET:
            notifications = []
            for notifications_item_data in _notifications:
                notifications_item = CreatorNotification.from_dict(notifications_item_data)

                notifications.append(notifications_item)

        creator_notification_category = cls(
            notification_category_name=notification_category_name,
            localized_notification_category_name=localized_notification_category_name,
            notifications=notifications,
        )

        return creator_notification_category
