from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_item_configuration_api_models_response_item_category import (
        RobloxItemConfigurationApiModelsResponseItemCategory,
    )


T = TypeVar("T", bound="RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse")


@_attrs_define
class RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse:
    """Defines the response model for POST v1/items/categories/batch.

    Attributes:
        item_categories (list[RobloxItemConfigurationApiModelsResponseItemCategory] | Unset): The category of each
            requested asset or bundle, in request order.
    """

    item_categories: list[RobloxItemConfigurationApiModelsResponseItemCategory] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        item_categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.item_categories, Unset):
            item_categories = []
            for item_categories_item_data in self.item_categories:
                item_categories_item = item_categories_item_data.to_dict()
                item_categories.append(item_categories_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if item_categories is not UNSET:
            field_dict["itemCategories"] = item_categories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_item_configuration_api_models_response_item_category import (
            RobloxItemConfigurationApiModelsResponseItemCategory,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _item_categories = d.pop("itemCategories", UNSET)
        item_categories: list[RobloxItemConfigurationApiModelsResponseItemCategory] | Unset = UNSET
        if _item_categories is not UNSET:
            item_categories = []
            for item_categories_item_data in _item_categories:
                item_categories_item = RobloxItemConfigurationApiModelsResponseItemCategory.from_dict(
                    item_categories_item_data
                )

                item_categories.append(item_categories_item)

        roblox_item_configuration_api_models_response_batch_get_item_categories_response = cls(
            item_categories=item_categories,
        )

        return roblox_item_configuration_api_models_response_batch_get_item_categories_response
