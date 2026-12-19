from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_notification_category import CreatorNotificationCategory


T = TypeVar("T", bound="GetAllCreatorNotificationSettingsResponse")


@_attrs_define
class GetAllCreatorNotificationSettingsResponse:
    """Response object to get all Creator Notifications settings from Creator Hub.

    Attributes:
        categories (list[CreatorNotificationCategory] | Unset):
    """

    categories: list[CreatorNotificationCategory] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = []
            for categories_item_data in self.categories:
                categories_item = categories_item_data.to_dict()
                categories.append(categories_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if categories is not UNSET:
            field_dict["categories"] = categories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_notification_category import CreatorNotificationCategory  # noqa: PLC0415

        d = dict(src_dict)
        _categories = d.pop("categories", UNSET)
        categories: list[CreatorNotificationCategory] | Unset = UNSET
        if _categories is not UNSET:
            categories = []
            for categories_item_data in _categories:
                categories_item = CreatorNotificationCategory.from_dict(categories_item_data)

                categories.append(categories_item)

        get_all_creator_notification_settings_response = cls(
            categories=categories,
        )

        return get_all_creator_notification_settings_response
