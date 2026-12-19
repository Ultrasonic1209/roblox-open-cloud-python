from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NotificationStatus")


@_attrs_define
class NotificationStatus:
    """Request for setting a notification's read status.

    Attributes:
        status (bool): true to mark the notification as read; false to mark it as unread.
    """

    status: bool

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        notification_status = cls(
            status=status,
        )

        return notification_status
