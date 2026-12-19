from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shop_item import ShopItem
    from ..models.shops_api_category import ShopsApiCategory


T = TypeVar("T", bound="ListShopItemsResponse")


@_attrs_define
class ListShopItemsResponse:
    """Response body for the ListShopItems endpoint.

    Attributes:
        items (list[ShopItem]): List of shop items for the requested page. May be empty but still have more items in the
            next page.
        categories (list[ShopsApiCategory]): Full catalog of categories for this shop. Returned in full on every
            paginated response.
        next_page_token (None | str | Unset): Cursor to pass as `pageToken` to retrieve the next page, or null if there
            are no more pages.
    """

    items: list[ShopItem]
    categories: list[ShopsApiCategory]
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "categories": categories,
            }
        )
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shop_item import ShopItem  # noqa: PLC0415
        from ..models.shops_api_category import ShopsApiCategory  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ShopItem.from_dict(items_item_data)

            items.append(items_item)

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = ShopsApiCategory.from_dict(categories_item_data)

            categories.append(categories_item)

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        list_shop_items_response = cls(
            items=items,
            categories=categories,
            next_page_token=next_page_token,
        )

        return list_shop_items_response
