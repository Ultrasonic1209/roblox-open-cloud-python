from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.entry_point import EntryPoint
    from ..models.notification_setting import NotificationSetting
    from ..models.out_of_experience_summary import OutOfExperienceSummary
    from ..models.scope import Scope
    from ..models.shops_api_category import ShopsApiCategory


T = TypeVar("T", bound="GetShopConfigResponse")


@_attrs_define
class GetShopConfigResponse:
    """Response body for the GetCreatorShopConfig endpoint.

    Attributes:
        shop_id (int): The server-assigned identifier of the shop.
        name (str): The shop display name.
        scope (Scope): Identifies the shop to operate on.
        entry_points (list[EntryPoint]): Entry points configured for this shop.
        notification_settings (list[NotificationSetting]): Notification settings for this shop. Settings the creator
            hasn't changed use their default value.
        out_of_experience_summary (OutOfExperienceSummary): Aggregate out-of-experience eligibility for a shop.
        categories (list[ShopsApiCategory] | Unset): Category catalog for this shop. null when `shopView=Base`;
            populated when `shopView=Full`.
    """

    shop_id: int
    name: str
    scope: Scope
    entry_points: list[EntryPoint]
    notification_settings: list[NotificationSetting]
    out_of_experience_summary: OutOfExperienceSummary
    categories: list[ShopsApiCategory] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        shop_id = self.shop_id

        name = self.name

        scope = self.scope.to_dict()

        entry_points = []
        for entry_points_item_data in self.entry_points:
            entry_points_item = entry_points_item_data.to_dict()
            entry_points.append(entry_points_item)

        notification_settings = []
        for notification_settings_item_data in self.notification_settings:
            notification_settings_item = notification_settings_item_data.to_dict()
            notification_settings.append(notification_settings_item)

        out_of_experience_summary = self.out_of_experience_summary.to_dict()

        categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = []
            for categories_item_data in self.categories:
                categories_item = categories_item_data.to_dict()
                categories.append(categories_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shopId": shop_id,
                "name": name,
                "scope": scope,
                "entryPoints": entry_points,
                "notificationSettings": notification_settings,
                "outOfExperienceSummary": out_of_experience_summary,
            }
        )
        if categories is not UNSET:
            field_dict["categories"] = categories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entry_point import EntryPoint  # noqa: PLC0415
        from ..models.notification_setting import NotificationSetting  # noqa: PLC0415
        from ..models.out_of_experience_summary import OutOfExperienceSummary  # noqa: PLC0415
        from ..models.scope import Scope  # noqa: PLC0415
        from ..models.shops_api_category import ShopsApiCategory  # noqa: PLC0415

        d = dict(src_dict)
        shop_id = d.pop("shopId")

        name = d.pop("name")

        scope = Scope.from_dict(d.pop("scope"))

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

        out_of_experience_summary = OutOfExperienceSummary.from_dict(d.pop("outOfExperienceSummary"))

        _categories = d.pop("categories", UNSET)
        categories: list[ShopsApiCategory] | Unset = UNSET
        if _categories is not UNSET:
            categories = []
            for categories_item_data in _categories:
                categories_item = ShopsApiCategory.from_dict(categories_item_data)

                categories.append(categories_item)

        get_shop_config_response = cls(
            shop_id=shop_id,
            name=name,
            scope=scope,
            entry_points=entry_points,
            notification_settings=notification_settings,
            out_of_experience_summary=out_of_experience_summary,
            categories=categories,
        )

        return get_shop_config_response
