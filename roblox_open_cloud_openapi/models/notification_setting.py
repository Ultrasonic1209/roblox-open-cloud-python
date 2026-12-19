from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NotificationSetting")


@_attrs_define
class NotificationSetting:
    """A shop notification setting (e.g. FreeTrialTopBarChip).

    Attributes:
        name (str): Stable identifier for the notification.
        is_enabled (bool): Whether the notification is enabled.
    """

    name: str
    is_enabled: bool

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "isEnabled": is_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        is_enabled = d.pop("isEnabled")

        notification_setting = cls(
            name=name,
            is_enabled=is_enabled,
        )

        return notification_setting
