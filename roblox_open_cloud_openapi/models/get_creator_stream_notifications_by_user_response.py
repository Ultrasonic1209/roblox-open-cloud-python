from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.creator_stream_notification import CreatorStreamNotification


T = TypeVar("T", bound="GetCreatorStreamNotificationsByUserResponse")


@_attrs_define
class GetCreatorStreamNotificationsByUserResponse:
    """A page of creator notifications.

    Attributes:
        creator_stream_notifications (list[CreatorStreamNotification]): Notifications in the requested page.
        next_cursor (str): Cursor used to fetch the next page.
    """

    creator_stream_notifications: list[CreatorStreamNotification]
    next_cursor: str

    def to_dict(self) -> dict[str, Any]:
        creator_stream_notifications = []
        for creator_stream_notifications_item_data in self.creator_stream_notifications:
            creator_stream_notifications_item = creator_stream_notifications_item_data.to_dict()
            creator_stream_notifications.append(creator_stream_notifications_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorStreamNotifications": creator_stream_notifications,
                "nextCursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_stream_notification import CreatorStreamNotification  # noqa: PLC0415

        d = dict(src_dict)
        creator_stream_notifications = []
        _creator_stream_notifications = d.pop("creatorStreamNotifications")
        for creator_stream_notifications_item_data in _creator_stream_notifications:
            creator_stream_notifications_item = CreatorStreamNotification.from_dict(
                creator_stream_notifications_item_data
            )

            creator_stream_notifications.append(creator_stream_notifications_item)

        next_cursor = d.pop("nextCursor")

        get_creator_stream_notifications_by_user_response = cls(
            creator_stream_notifications=creator_stream_notifications,
            next_cursor=next_cursor,
        )

        return get_creator_stream_notifications_by_user_response
