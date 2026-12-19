from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.shop_overview import ShopOverview


T = TypeVar("T", bound="ListShopsByScopeResponse")


@_attrs_define
class ListShopsByScopeResponse:
    """Response body for the ListShopsByScope endpoint.

    Attributes:
        shops (list[ShopOverview]): List of shops in the requested scope.
    """

    shops: list[ShopOverview]

    def to_dict(self) -> dict[str, Any]:
        shops = []
        for shops_item_data in self.shops:
            shops_item = shops_item_data.to_dict()
            shops.append(shops_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shops": shops,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shop_overview import ShopOverview  # noqa: PLC0415

        d = dict(src_dict)
        shops = []
        _shops = d.pop("shops")
        for shops_item_data in _shops:
            shops_item = ShopOverview.from_dict(shops_item_data)

            shops.append(shops_item)

        list_shops_by_scope_response = cls(
            shops=shops,
        )

        return list_shops_by_scope_response
