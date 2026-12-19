from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpdateCreatorNotificationSettingsResponse")


@_attrs_define
class UpdateCreatorNotificationSettingsResponse:
    """Response object to update Creator Notifications settings from Creator Hub."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        update_creator_notification_settings_response = cls()

        return update_creator_notification_settings_response
