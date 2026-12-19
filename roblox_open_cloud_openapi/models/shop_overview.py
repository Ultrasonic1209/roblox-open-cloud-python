from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.entry_point import EntryPoint
    from ..models.notification_setting import NotificationSetting


T = TypeVar("T", bound="ShopOverview")


@_attrs_define
class ShopOverview:
    """Overview information for a shop.

    Attributes:
        shop_id (int): The shop ID.
        entry_points (list[EntryPoint]): Entry points configured for this shop.
        notification_settings (list[NotificationSetting]): Notification settings for this shop. Settings the creator
            hasn't changed use their default value.
    """

    shop_id: int
    entry_points: list[EntryPoint]
    notification_settings: list[NotificationSetting]

    def to_dict(self) -> dict[str, Any]:
        shop_id = self.shop_id

        entry_points = []
        for entry_points_item_data in self.entry_points:
            entry_points_item = entry_points_item_data.to_dict()
            entry_points.append(entry_points_item)

        notification_settings = []
        for notification_settings_item_data in self.notification_settings:
            notification_settings_item = notification_settings_item_data.to_dict()
            notification_settings.append(notification_settings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shopId": shop_id,
                "entryPoints": entry_points,
                "notificationSettings": notification_settings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entry_point import EntryPoint  # noqa: PLC0415
        from ..models.notification_setting import NotificationSetting  # noqa: PLC0415

        d = dict(src_dict)
        shop_id = d.pop("shopId")

        entry_points = []
        _entry_points = d.pop("entryPoints")
        for entry_points_item_data in _entry_points:
            entry_points_item = EntryPoint.from_dict(entry_points_item_data)

            entry_points.append(entry_points_item)

        notification_settings = []
        _notification_settings = d.pop("notificationSettings")
        for notification_settings_item_data in _notification_settings:
            notification_settings_item = NotificationSetting.from_dict(notification_settings_item_data)

            notification_settings.append(notification_settings_item)

        shop_overview = cls(
            shop_id=shop_id,
            entry_points=entry_points,
            notification_settings=notification_settings,
        )

        return shop_overview
