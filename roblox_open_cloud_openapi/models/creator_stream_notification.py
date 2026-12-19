from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_stream_notification_content import CreatorStreamNotificationContent


T = TypeVar("T", bound="CreatorStreamNotification")


@_attrs_define
class CreatorStreamNotification:
    """A notification in a user's creator notification stream.

    Attributes:
        notification_id (str): Unique identifier for the notification.
        notification_type (str): Type of notification.
        reference_id (str): Identifier for the notification's source template or subtype.
        sender_user_id (int | Unset): ID of the user that sent the notification.
        created_utc_time_in_ms (int | Unset): Time the notification was created, as a Unix timestamp in milliseconds.
        updated_utc_time_in_ms (int | Unset): Time the notification was last updated, as a Unix timestamp in
            milliseconds.
        creator_stream_notification_content (CreatorStreamNotificationContent | None | Unset): Content displayed to the
            user.
        read (bool | Unset): Whether the notification has been read.
        read_utc_time_in_ms (int | Unset): Time the notification was read, as a Unix timestamp in milliseconds.
    """

    notification_id: str
    notification_type: str
    reference_id: str
    sender_user_id: int | Unset = UNSET
    created_utc_time_in_ms: int | Unset = UNSET
    updated_utc_time_in_ms: int | Unset = UNSET
    creator_stream_notification_content: CreatorStreamNotificationContent | None | Unset = UNSET
    read: bool | Unset = UNSET
    read_utc_time_in_ms: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_stream_notification_content import CreatorStreamNotificationContent  # noqa: PLC0415

        notification_id = self.notification_id

        notification_type = self.notification_type

        reference_id = self.reference_id

        sender_user_id = self.sender_user_id

        created_utc_time_in_ms = self.created_utc_time_in_ms

        updated_utc_time_in_ms = self.updated_utc_time_in_ms

        creator_stream_notification_content: dict[str, Any] | None | Unset
        if isinstance(self.creator_stream_notification_content, Unset):
            creator_stream_notification_content = UNSET
        elif isinstance(self.creator_stream_notification_content, CreatorStreamNotificationContent):
            creator_stream_notification_content = self.creator_stream_notification_content.to_dict()
        else:
            creator_stream_notification_content = self.creator_stream_notification_content

        read = self.read

        read_utc_time_in_ms = self.read_utc_time_in_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "notificationId": notification_id,
                "notificationType": notification_type,
                "referenceId": reference_id,
            }
        )
        if sender_user_id is not UNSET:
            field_dict["senderUserId"] = sender_user_id
        if created_utc_time_in_ms is not UNSET:
            field_dict["createdUtcTimeInMs"] = created_utc_time_in_ms
        if updated_utc_time_in_ms is not UNSET:
            field_dict["updatedUtcTimeInMs"] = updated_utc_time_in_ms
        if creator_stream_notification_content is not UNSET:
            field_dict["creatorStreamNotificationContent"] = creator_stream_notification_content
        if read is not UNSET:
            field_dict["read"] = read
        if read_utc_time_in_ms is not UNSET:
            field_dict["readUtcTimeInMs"] = read_utc_time_in_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_stream_notification_content import CreatorStreamNotificationContent  # noqa: PLC0415

        d = dict(src_dict)
        notification_id = d.pop("notificationId")

        notification_type = d.pop("notificationType")

        reference_id = d.pop("referenceId")

        sender_user_id = d.pop("senderUserId", UNSET)

        created_utc_time_in_ms = d.pop("createdUtcTimeInMs", UNSET)

        updated_utc_time_in_ms = d.pop("updatedUtcTimeInMs", UNSET)

        def _parse_creator_stream_notification_content(data: object) -> CreatorStreamNotificationContent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_stream_notification_content_type_1 = CreatorStreamNotificationContent.from_dict(data)

                return creator_stream_notification_content_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorStreamNotificationContent | None | Unset, data)

        creator_stream_notification_content = _parse_creator_stream_notification_content(
            d.pop("creatorStreamNotificationContent", UNSET)
        )

        read = d.pop("read", UNSET)

        read_utc_time_in_ms = d.pop("readUtcTimeInMs", UNSET)

        creator_stream_notification = cls(
            notification_id=notification_id,
            notification_type=notification_type,
            reference_id=reference_id,
            sender_user_id=sender_user_id,
            created_utc_time_in_ms=created_utc_time_in_ms,
            updated_utc_time_in_ms=updated_utc_time_in_ms,
            creator_stream_notification_content=creator_stream_notification_content,
            read=read,
            read_utc_time_in_ms=read_utc_time_in_ms,
        )

        return creator_stream_notification
