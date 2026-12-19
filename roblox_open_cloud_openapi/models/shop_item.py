from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.external_eligibility import ExternalEligibility

if TYPE_CHECKING:
    from ..models.item_identifier import ItemIdentifier
    from ..models.shops_api_category import ShopsApiCategory


T = TypeVar("T", bound="ShopItem")


@_attrs_define
class ShopItem:
    """An item listed in a shop.

    Attributes:
        item (ItemIdentifier): Identifies an item by its type and ID.
        name (str): Item/product name.
        is_visible_in_shop (bool): Indicates whether the item is visible in the shop.
        external_eligibility (ExternalEligibility): Whether a shop item is eligible to appear on out-of-experience
            surfaces
            (Homepage, Omnisearch, etc.).
        category (ShopsApiCategory): Grouping of items within a shop.
        image_asset_id (int): Asset ID of the image representing this item. Zero if unavailable.
    """

    item: ItemIdentifier
    name: str
    is_visible_in_shop: bool
    external_eligibility: ExternalEligibility
    category: ShopsApiCategory
    image_asset_id: int

    def to_dict(self) -> dict[str, Any]:
        item = self.item.to_dict()

        name = self.name

        is_visible_in_shop = self.is_visible_in_shop

        external_eligibility = self.external_eligibility.value

        category = self.category.to_dict()

        image_asset_id = self.image_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "item": item,
                "name": name,
                "isVisibleInShop": is_visible_in_shop,
                "externalEligibility": external_eligibility,
                "category": category,
                "imageAssetId": image_asset_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.item_identifier import ItemIdentifier  # noqa: PLC0415
        from ..models.shops_api_category import ShopsApiCategory  # noqa: PLC0415

        d = dict(src_dict)
        item = ItemIdentifier.from_dict(d.pop("item"))

        name = d.pop("name")

        is_visible_in_shop = d.pop("isVisibleInShop")

        external_eligibility = ExternalEligibility(d.pop("externalEligibility"))

        category = ShopsApiCategory.from_dict(d.pop("category"))

        image_asset_id = d.pop("imageAssetId")

        shop_item = cls(
            item=item,
            name=name,
            is_visible_in_shop=is_visible_in_shop,
            external_eligibility=external_eligibility,
            category=category,
            image_asset_id=image_asset_id,
        )

        return shop_item
