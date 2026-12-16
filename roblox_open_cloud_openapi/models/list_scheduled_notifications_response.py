from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scheduled_notification_resource import ScheduledNotificationResource


T = TypeVar("T", bound="ListScheduledNotificationsResponse")


@_attrs_define
class ListScheduledNotificationsResponse:
    """
    Attributes:
        notifications (list[ScheduledNotificationResource] | None | Unset):
        next_page_token (None | str | Unset):
    """

    notifications: list[ScheduledNotificationResource] | None | Unset = UNSET
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        notifications: list[dict[str, Any]] | None | Unset
        if isinstance(self.notifications, Unset):
            notifications = UNSET
        elif isinstance(self.notifications, list):
            notifications = []
            for notifications_type_0_item_data in self.notifications:
                notifications_type_0_item = notifications_type_0_item_data.to_dict()
                notifications.append(notifications_type_0_item)

        else:
            notifications = self.notifications

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scheduled_notification_resource import ScheduledNotificationResource  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_notifications(data: object) -> list[ScheduledNotificationResource] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notifications_type_0 = []
                _notifications_type_0 = data
                for notifications_type_0_item_data in _notifications_type_0:
                    notifications_type_0_item = ScheduledNotificationResource.from_dict(notifications_type_0_item_data)

                    notifications_type_0.append(notifications_type_0_item)

                return notifications_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ScheduledNotificationResource] | None | Unset, data)

        notifications = _parse_notifications(d.pop("notifications", UNSET))

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        list_scheduled_notifications_response = cls(
            notifications=notifications,
            next_page_token=next_page_token,
        )

        return list_scheduled_notifications_response
