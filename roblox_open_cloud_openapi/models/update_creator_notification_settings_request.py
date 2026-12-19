from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_notification import CreatorNotification


T = TypeVar("T", bound="UpdateCreatorNotificationSettingsRequest")


@_attrs_define
class UpdateCreatorNotificationSettingsRequest:
    """Request object to update Creator Notifications settings from Creator Hub.

    Attributes:
        user_id (int | Unset): Uniquely identify the user.
        notifications_settings (list[CreatorNotification] | Unset):
    """

    user_id: int | Unset = UNSET
    notifications_settings: list[CreatorNotification] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        notifications_settings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.notifications_settings, Unset):
            notifications_settings = []
            for notifications_settings_item_data in self.notifications_settings:
                notifications_settings_item = notifications_settings_item_data.to_dict()
                notifications_settings.append(notifications_settings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if notifications_settings is not UNSET:
            field_dict["notificationsSettings"] = notifications_settings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_notification import CreatorNotification  # noqa: PLC0415

        d = dict(src_dict)
        user_id = d.pop("userId", UNSET)

        _notifications_settings = d.pop("notificationsSettings", UNSET)
        notifications_settings: list[CreatorNotification] | Unset = UNSET
        if _notifications_settings is not UNSET:
            notifications_settings = []
            for notifications_settings_item_data in _notifications_settings:
                notifications_settings_item = CreatorNotification.from_dict(notifications_settings_item_data)

                notifications_settings.append(notifications_settings_item)

        update_creator_notification_settings_request = cls(
            user_id=user_id,
            notifications_settings=notifications_settings,
        )

        return update_creator_notification_settings_request
